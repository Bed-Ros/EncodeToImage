package main

import (
	"bytes"
	"fmt"
	"image"
	_ "image/jpeg"
	"os"
	"strconv"
)

func LoadImage(path string) image.Image {
	dat, err := os.ReadFile(path)
	if err != nil {
		panic(err)
	}
	img, _, err := image.Decode(bytes.NewReader(dat))
	if err != nil {
		panic(err)
	}
	return img
}

type Line struct {
	IsWhite bool
	Length  int
}

func (l Line) String() string {
	symbol := "b"
	if l.IsWhite {
		symbol = "w"
	}
	return symbol + strconv.Itoa(l.Length)
}

func ImageToLines(img image.Image) []Line {
	magicNum := 65535 * 3 / 2 //самый серый цвет
	var result []Line
	curCount := 0
	var prevColorIsWhite bool
	firstColor := true
	for y := img.Bounds().Min.Y; y < img.Bounds().Max.Y; y++ {
		for x := img.Bounds().Min.X; x < img.Bounds().Max.X; x++ {
			r, g, b, _ := img.At(x, y).RGBA()
			channelsSum := r + g + b
			curColorIsWhite := int(channelsSum) > magicNum
			if firstColor {
				prevColorIsWhite = curColorIsWhite
				firstColor = false
			}
			if prevColorIsWhite == curColorIsWhite {
				curCount++
			} else if curCount > 0 {
				result = append(result, Line{IsWhite: prevColorIsWhite, Length: curCount})
				curCount = 1
				prevColorIsWhite = !prevColorIsWhite
			}
		}
	}
	if curCount > 0 {
		result = append(result, Line{IsWhite: prevColorIsWhite, Length: curCount})
	}
	return result
}

func LinesToMorse(lines []Line, symbolsIsWhite bool) [][]string {
	var result [][]string
	var curWord []string
	curSymbol := ""
	for _, line := range lines {
		if line.IsWhite == symbolsIsWhite {
			if line.Length == 1 {
				curSymbol += "."
			} else if line.Length == 3 {
				curSymbol += "-"
			}
		} else {
			if line.Length == 3 {
				curWord = append(curWord, curSymbol)
				curSymbol = ""
			} else if line.Length >= 7 {
				curWord = append(curWord, curSymbol)
				curSymbol = ""
				result = append(result, curWord)
				curWord = nil
			}
		}
	}
	return result
}

func MorseToText(words [][]string, isCyrillic bool) string {
	var result string
	for _, word := range words {
		for _, symbol := range word {
			if isCyrillic {
				result += MorseCyrillicDictionary[symbol]
			} else {
				result += MorseLatinDictionary[symbol]
			}
		}
		result += " "
	}
	return result
}

func main() {
	ava := LoadImage("./ava.jpg")
	lines := ImageToLines(ava)
	fmt.Println(lines)
	morse := LinesToMorse(lines, true)
	fmt.Println(morse[:10])
	fmt.Println(MorseToText(morse, true))
	fmt.Println(MorseToText(morse, false))
}
