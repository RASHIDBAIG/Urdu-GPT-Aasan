# Urdu-GPT-Aasan
Apna Urdu AI khud banayein! Ek chhota, saaf aur CPU par chalne wala Urdu LLM banane ka aasan tareeqa (LoRA fine-tuning)
# Urdu-GPT-Aasan 🇵🇰 (اردو جی پی ٹی آسان)

Salam! 

Bhai, agar aapne bhi kabhi socha hai ke "yaar apna ek Urdu AI banau", lekin YouTube aur GitHub par jo English tutorials hain unko dekh kar dimagh kharab ho jata hai... toh ye repo aapke liye hai. 

Yahan main koi bara professor banne nahi aaya. Bas jo maine khud seekha, wo aapko asaan alfaz mein de raha hoon. Bade models (jaise ChatGPT) se Urdu mein baat karein toh wo ajeeb ajeeb jawab dete hain (aadhi Urdu, aadhi English). Toh maine socha ek chhota sa, desi aur saaf model banaya jaye jo sirf Urdu samjhe.

## Ye kya hai? 🤔
Ye ek **Clear Lab** hai. Yahan hum scratch se kuch nahi bana rahe, balke ek pehle se majood chhote model (Qwen 1.5B) ko utha kar usko Urdu sikhayenge (Fine-tuning). 

- **Model:** Qwen2.5-1.5B
- **Tareeqa:** LoRA (matlab aapka laptop ya free Colab bhi isko handle kar lega, koi A100 GPU ki zaroorat nahi).
- **Data:** Pakistan Sovereign AI aur Urdu-Instruct dataset use kar rahe hain.

## Setup Kaise Karein? 🛠️
Filehhal main training ka code aur data cleaning ka script add kar raha hoon. (Thoda sa busy tha, jald hi push karunga).

Agar aapko intezar nahi hai toh:
1. Is repo ko **Star** de dein.
2. Apna Colab khol kar `transformers` aur `peft` install karein.

## Kyun banaya? 
Kyunki internet par Urdu AI ke naam par sirf UI (Chatbot banane wale) projects hain. Asli training ka code kisi ne asaan tareeqe se share nahi kiya. Main chahta hoon ke Pakistan aur India ke students isko chala kar apna model train karein.

Koi masla ho toh Issue mein likh dena, main insaan hoon, jawab zaroor dunga. 

— *Rashidbaig*
