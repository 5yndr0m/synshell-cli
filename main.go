package main

import (
	"fmt"
	"os"
	"strconv"
	"strings"
	"time"
)

func getCPUTicks() (float64, float64) {
	contents, _ := os.ReadFile("/proc/stat")
	lines := strings.Split(string(contents), "\n")
	fields := strings.Fields(lines[0])

	var total float64
	for i := 1; i < len(fields); i++ {
		val, _ := strconv.ParseFloat(fields[i], 64)
		total += val
	}
	idle, _ := strconv.ParseFloat(fields[4], 64)
	return idle, total
}

func getCPUUsage() float64 {
	idle1, total1 := getCPUTicks()
	time.Sleep(200 * time.Millisecond)
	idle2, total2 := getCPUTicks()

	idleDelta := idle2 - idle1
	totalDelta := total2 - total1
	return 100 * (1.0 - idleDelta/totalDelta)
}

func getRAMUsage() float64 {
	contents, _ := os.ReadFile("/proc/meminfo")
	lines := strings.Split(string(contents), "\n")

	var total, available float64

	for _, line := range lines {
		if strings.HasPrefix(line, "MemTotal:") {
			fields := strings.Fields(line)
			total, _ = strconv.ParseFloat(fields[1], 64)
		}
		if strings.HasPrefix(line, "MemAvailable:") {
			fields := strings.Fields(line)
			available, _ = strconv.ParseFloat(fields[1], 64)
		}
	}

	if total == 0 {
		return 0
	}
	return 100 * (1.0 - available/total)
}

func main() {
	args := os.Args
	fmt.Println("Program started...")

	if len(args) > 1 && args[1] == "--cpu" {
		fmt.Printf("%.1f%%\n", getCPUUsage())
		return
	}

	if len(args) > 1 && args[1] == "--ram" {
		fmt.Printf("%.1f%%\n", getRAMUsage())
		return
	}

	for {
		cpu := getCPUUsage()
		ram := getRAMUsage()

		fmt.Printf("{\"cpu\": %.1f, \"ram\": %.1f}\n", cpu, ram)
		time.Sleep(1 * time.Second)
	}

}
