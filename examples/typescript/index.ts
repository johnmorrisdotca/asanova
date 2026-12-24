import "@johnmorrisdotca/asanova";
import metadata from "@johnmorrisdotca/asanova/metadata.json" with { type: "json" };

export type Weight = 400 | 700;

/** The canvas or CSS `font` shorthand for Asanova at a size in pixels. */
export const asanova = (size: number, weight: Weight = 400): string => `${weight} ${size}px "${metadata.family}"`;
