//go:build !windows

package main

import "net/http"

func listPrinters() ([]string, error) { return []string{"Teste"}, nil }
func rawPrint(p string, d []byte) error { println(string(d)); return nil }
func run(mux *http.ServeMux)            { http.ListenAndServe("127.0.0.1:9123", mux) }
