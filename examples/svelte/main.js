import { mount } from "svelte";
import AsanovaTitle from "./AsanovaTitle.svelte";

mount(AsanovaTitle, { target: document.getElementById("app"), props: { title: "KAMINARI", kana: "かみなり" } });
