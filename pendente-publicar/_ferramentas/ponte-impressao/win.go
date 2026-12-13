//go:build windows

package main

import (
	"errors"
	"net/http"
	"os"
	"syscall"
	"unsafe"
)

var (
	winspool       = syscall.NewLazyDLL("winspool.drv")
	pEnum          = winspool.NewProc("EnumPrintersW")
	pOpen          = winspool.NewProc("OpenPrinterW")
	pClose         = winspool.NewProc("ClosePrinter")
	pStartDoc      = winspool.NewProc("StartDocPrinterW")
	pEndDoc        = winspool.NewProc("EndDocPrinter")
	pStartPage     = winspool.NewProc("StartPagePrinter")
	pEndPage       = winspool.NewProc("EndPagePrinter")
	pWrite         = winspool.NewProc("WritePrinter")
	pGetDefault    = winspool.NewProc("GetDefaultPrinterW")
)

func listPrinters() ([]string, error) {
	var need, ret uint32
	const flags = 2 | 4 // LOCAL | CONNECTIONS
	pEnum.Call(flags, 0, 4, 0, 0, uintptr(unsafe.Pointer(&need)), uintptr(unsafe.Pointer(&ret)))
	if need == 0 {
		return []string{}, nil
	}
	buf := make([]byte, need)
	r, _, e := pEnum.Call(flags, 0, 4, uintptr(unsafe.Pointer(&buf[0])), uintptr(need), uintptr(unsafe.Pointer(&need)), uintptr(unsafe.Pointer(&ret)))
	if r == 0 {
		return nil, e
	}
	out := []string{}
	sz := 3 * unsafe.Sizeof(uintptr(0))
	for i := uint32(0); i < ret; i++ {
		p := *(**uint16)(unsafe.Pointer(&buf[uintptr(i)*sz]))
		out = append(out, syscall.UTF16ToString((*[1 << 12]uint16)(unsafe.Pointer(p))[:]))
	}
	return out, nil
}

type docInfo struct {
	name, out, typ *uint16
}

func rawPrint(printer string, data []byte) error {
	n, _ := syscall.UTF16PtrFromString(printer)
	var h syscall.Handle
	if r, _, e := pOpen.Call(uintptr(unsafe.Pointer(n)), uintptr(unsafe.Pointer(&h)), 0); r == 0 {
		return errors.New("impressora nao encontrada: " + e.Error())
	}
	defer pClose.Call(uintptr(h))
	dn, _ := syscall.UTF16PtrFromString("Pedido")
	dt, _ := syscall.UTF16PtrFromString("RAW")
	di := docInfo{name: dn, typ: dt}
	if r, _, e := pStartDoc.Call(uintptr(h), 1, uintptr(unsafe.Pointer(&di))); r == 0 {
		return e
	}
	defer pEndDoc.Call(uintptr(h))
	pStartPage.Call(uintptr(h))
	var w uint32
	r, _, e := pWrite.Call(uintptr(h), uintptr(unsafe.Pointer(&data[0])), uintptr(len(data)), uintptr(unsafe.Pointer(&w)))
	pEndPage.Call(uintptr(h))
	if r == 0 {
		return e
	}
	return nil
}

func run(mux *http.ServeMux) {
	// evita duas copias abertas
	m, _ := syscall.UTF16PtrFromString("Global\\PonteImpressaoRecanto")
	k := syscall.NewLazyDLL("kernel32.dll").NewProc("CreateMutexW")
	k.Call(0, 0, uintptr(unsafe.Pointer(m)))
	if syscall.GetLastError() == syscall.Errno(183) {
		os.Exit(0)
	}
	if ex, err := os.Executable(); err == nil {
		d := os.Getenv("APPDATA") + `\Microsoft\Windows\Start Menu\Programs\Startup\PonteImpressao.exe`
		if ex != d {
			if b, err := os.ReadFile(ex); err == nil {
				os.WriteFile(d, b, 0755)
			}
		}
	}
	http.ListenAndServe("127.0.0.1:9123", mux)
}
