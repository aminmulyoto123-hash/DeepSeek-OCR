# Clone Apps CLI

CLI sederhana untuk mengkloning repository template aplikasi dan menyesuaikan nama serta lokasi aplikasi baru.

## Instalasi

1. Pastikan `node` dan `npm` telah terpasang.
2. Jalankan `npm install`.

## Penggunaan

```
npx clone-apps <repo-url> [options]
```

### Opsi

- `-n, --name <name>`: nama aplikasi baru.
- `-d, --destination <path>`: path tujuan cloning. Default `.`.
- `-b, --branch <branch>`: branch repo yang akan dikloning.

Jika argumen tidak diberikan, CLI akan menampilkan prompt interaktif untuk mengisi data yang diperlukan.

## Contoh

```
npx clone-apps https://github.com/user/template-app -n my-app -d ./projects
```

atau tanpa argumen:

```
npx clone-apps
```
Dan ikuti instruksi prompt.
