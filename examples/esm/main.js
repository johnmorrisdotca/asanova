import "@johnmorrisdotca/asanova";

// Wait for the font before measuring text or drawing on a canvas.
await document.fonts.load('400 32px "Asanova"', "MARS カセイ");
await document.fonts.load('700 32px "Asanova"', "KAMINARI カミナリ");

const canvas = document.querySelector("canvas");
const context = canvas.getContext("2d");
context.font = '700 48px "Asanova"';
context.fillText("KAMINARI カミナリ", 0, 56);
context.font = '400 32px "Asanova"';
context.fillText("MARS カセイ", 0, 104);
