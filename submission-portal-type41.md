# TruthCheck Oracle — teks pengajuan Portal (contribution type 41)

Semua teks di bawah ini siap salin ke form "Submit contribution" di
GenLayer Portal. Panjang tiap teks sudah dicek terhadap batas form.
Yang masih harus diisi Fariza sendiri ditandai [ISI SENDIRI].

---

## 1. Project Name

```
TruthCheck Oracle
```

## 2. Primary Tag + Tag 1 + Tag 2

(Pilih dari dropdown di form — opsi pastinya hanya terlihat di form.)

- Primary Tag: `Oracle`
- Tag 1: `AI Agents`
- Tag 2: `Dispute Resolution`

Kalau "Oracle" tidak ada di dropdown, pilih yang paling dekat
(misalnya `AI` / `Tools`), lalu sesuaikan Tag 1 dan Tag 2.

## 3. One-liner (maks 100 karakter — ini 82 karakter)

```
An oracle that resolves conflicting claims — validators decide which side is true.
```

## 4. Description (maks 1000 karakter — ini 796 karakter)

```
TruthCheck Oracle is an intelligent contract that settles arguments with evidence instead of opinions. Anyone submits two conflicting claims plus a short piece of evidence and an optional source link. When resolve_dispute is called, GenLayer validators run an LLM judge over both claims and reach consensus on which one is more likely true — or say the evidence cannot decide. The verdict, winner code, and one or two sentences of reasoning are stored on-chain and readable by anyone through get_dispute. Use cases: fact-checking a disputed statement, settling a friendly bet about a fact, or letting two AI agents resolve a disagreement without a human referee. Built with the official GenLayer boilerplate patterns: gl.Contract, TreeMap/u256 storage, and exec_prompt inside strict_eq consensus.
```

## 5. Demo video (opsional)

Kosongkan — tidak ada video demo.

## 6. How-to steps (4 langkah)

Isi tiap langkah di form (Heading boleh dikosongkan / isi singkat):

**Langkah 1 — Heading: `Connect a wallet`**
```
Connect a wallet (MetaMask) to GenLayer Studio and get test GEN from the faucet.
```

**Langkah 2 — Heading: `Submit a dispute`**
```
Open the TruthCheck Oracle contract and call submit_dispute with two conflicting claims, a short piece of evidence, and an optional source URL. Save the dispute id it returns, for example dispute_0.
```

**Langkah 3 — Heading: `Resolve it`**
```
Call resolve_dispute with the dispute id and wait for validator consensus, about one to two minutes.
```

**Langkah 4 — Heading: `Read the verdict`**
```
Call get_dispute with the same id. It returns the winner (0 = Claim A, 1 = Claim B, -1 = undecided), the reasoning, and whether the dispute is resolved.
```

## 7. Expected verification outcome (maks 500 karakter — ini 345 karakter)

```
After following the steps, the steward sees a deployed TruthCheck Oracle contract on the Studio explorer, a new dispute created with submit_dispute, and the same dispute resolved after resolve_dispute: has_resolved is true, winner is 0 or 1, and reasoning holds one or two sentences explaining the decision. get_dispute_count returns at least 1.
```

## 8. Contract links (opsional)

```
https://explorer-studio.genlayer.com/address/[ISI SENDIRI — alamat kontrak setelah deploy di Studio]
```

## 9. Project links

- Website (WAJIB di form): `[ISI SENDIRI — isi dengan link repo GitHub yang sama dengan bawah, karena proyek ini belum punya website sendiri]`
- GitHub: `[ISI SENDIRI — https://github.com/farizasani/truthcheck-oracle atau nama repo yang kamu buat]`

## 10. Evidence (WAJIB — GitHub Repository)

```
[ISI SENDIRI — tempel link repo GitHub yang sama dengan di atas]
```

---

## Yang masih harus Fariza lakukan sendiri

1. **Buat repo GitHub sendiri** atas nama kamu (jangan minta Muse membuatkan
   akun/repo atas namamu): di GitHub → New repository → nama
   `truthcheck-oracle` (public) → upload semua file dari folder
   `~/workspace/genlayer-project/truthcheck-oracle/` (contracts/,
   README.md, requirements.txt).
2. **Deploy lewat GenLayer Studio** dengan test GEN (gratis, testnet):
   buka studio.genlayer.com → connect wallet MetaMask → klaim test GEN →
   buat kontrak baru → tempel isi `contracts/truthcheck_oracle.py` →
   deploy → salin alamat kontrak dari explorer-studio.genlayer.com.
3. **Isi link-link di atas** (Website, GitHub, Evidence, Contract link)
   dengan URL repo dan alamat kontrak yang sebenarnya.
4. **Isi form Portal** dengan teks di file ini, centang reCAPTCHA,
   lalu Submit contribution.

## Yang SUDAH jadi (jangan klaim lebih dari ini)

- Kode kontrak lengkap (`contracts/truthcheck_oracle.py`) — ditulis mengikuti
  pola boilerplate resmi GenLayer, belum di-lint dan belum di-deploy.
- README + requirements + semua teks form di file ini.
- **BELUM:** repo GitHub, deploy kontrak, alamat kontrak, demo video.
  Proyek ini belum live di mana pun.
