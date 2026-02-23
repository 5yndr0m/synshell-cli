package main

import (
	"fmt"
	"os"
	"synshell-cli/internal"
	"time"
)

func main() {
	args := os.Args
	fmt.Println("Program started...")

	if len(args) > 1 && args[1] == "--cpu" {
		fmt.Printf("%.1f%%\n", internal.GetCPUUsage())
		return
	}

	if len(args) > 1 && args[1] == "--ram" {
		fmt.Printf("%.1f%%\n", internal.GetRAMUsage())
		return
	}

	for {
		cpu := internal.GetCPUUsage()
		ram := internal.GetRAMUsage()

		fmt.Printf("{\"cpu\": %.1f, \"ram\": %.1f}\n", cpu, ram)
		time.Sleep(1 * time.Second)
	}
}
