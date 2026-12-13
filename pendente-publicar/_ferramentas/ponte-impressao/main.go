package main

import (
	"encoding/json"
	"net/http"
	"strings"
)

type job struct {
	Printer string `json:"printer"`
	Text    string `json:"text"`
}

// CP850 para acentos
var cp850 = map[rune]byte{'Ç': 0x80, 'ü': 0x81, 'é': 0x82, 'â': 0x83, 'ä': 0x84, 'à': 0x85, 'ç': 0x87, 'ê': 0x88, 'ë': 0x89, 'è': 0x8a, 'ï': 0x8b, 'î': 0x8c, 'ì': 0x8d, 'Ä': 0x8e, 'É': 0x90, 'ô': 0x93, 'ö': 0x94, 'ò': 0x95, 'û': 0x96, 'ù': 0x97, 'Ö': 0x99, 'Ü': 0x9a, 'á': 0xa0, 'í': 0xa1, 'ó': 0xa2, 'ú': 0xa3, 'ñ': 0xa4, 'Ñ': 0xa5, 'ª': 0xa6, 'º': 0xa7, 'Á': 0xb5, 'Â': 0xb6, 'À': 0xb7, 'ã': 0xc6, 'Ã': 0xc7, 'Ê': 0xd2, 'Ë': 0xd3, 'È': 0xd4, 'Í': 0xd6, 'Î': 0xd7, 'Ï': 0xd8, 'Ì': 0xde, 'Ó': 0xe0, 'Ô': 0xe2, 'Ò': 0xe3, 'õ': 0xe4, 'Õ': 0xe5, 'Ú': 0xe9, 'Û': 0xea, 'Ù': 0xeb, '·': 0xfa, '°': 0xf8}

func build(t string) []byte {
	b := []byte{0x1b, '@', 0x1b, 't', 2}
	for _, ln := range strings.Split(strings.ReplaceAll(t, "\r", ""), "\n") {
		big := false
		if strings.HasPrefix(ln, "\x01") { // linha grande e em negrito
			big = true
			ln = ln[1:]
		}
		if big {
			b = append(b, 0x1d, '!', 0x11, 0x1b, 'E', 1)
		}
		for _, r := range ln {
			if r < 128 {
				b = append(b, byte(r))
			} else if c, ok := cp850[r]; ok {
				b = append(b, c)
			} else {
				b = append(b, '?')
			}
		}
		if big {
			b = append(b, 0x1b, 'E', 0, 0x1d, '!', 0)
		}
		b = append(b, '\n')
	}
	b = append(b, '\n', '\n', '\n', '\n', 0x1d, 'V', 66, 0)
	return b
}

func cors(w http.ResponseWriter) {
	h := w.Header()
	h.Set("Access-Control-Allow-Origin", "*")
	h.Set("Access-Control-Allow-Headers", "*")
	h.Set("Access-Control-Allow-Methods", "GET,POST,OPTIONS")
	h.Set("Access-Control-Allow-Private-Network", "true")
}

func main() {
	mux := http.NewServeMux()
	mux.HandleFunc("/ping", func(w http.ResponseWriter, r *http.Request) {
		cors(w)
		w.Write([]byte("ok"))
	})
	mux.HandleFunc("/printers", func(w http.ResponseWriter, r *http.Request) {
		cors(w)
		if r.Method == "OPTIONS" {
			return
		}
		l, err := listPrinters()
		if err != nil {
			http.Error(w, err.Error(), 500)
			return
		}
		json.NewEncoder(w).Encode(l)
	})
	mux.HandleFunc("/print", func(w http.ResponseWriter, r *http.Request) {
		cors(w)
		if r.Method == "OPTIONS" {
			return
		}
		var j job
		if json.NewDecoder(http.MaxBytesReader(w, r.Body, 1<<20)).Decode(&j) != nil || j.Printer == "" {
			http.Error(w, "pedido invalido", 400)
			return
		}
		if err := rawPrint(j.Printer, build(j.Text)); err != nil {
			http.Error(w, err.Error(), 500)
			return
		}
		w.Write([]byte("ok"))
	})
	run(mux)
}
