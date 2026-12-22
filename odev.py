"""Yazılım Mimarisi - Gözlemci (Observer) tasarım kalıbı.

Bir dersin boş kontenjanı değiştiğinde yalnızca o dersi takip eden
öğrencilere otomatik bildirim gönderilir. Çalıştırmak için: python observer.py
"""

from abc import ABC, abstractmethod


class Gozlemci(ABC):
    """Observer: Bildirim alabilen tüm nesnelerin ortak arayüzü."""

    @abstractmethod
    def guncelle(self, ders_adi: str, bos_yer: int) -> None:
        pass


class Ogrenci(Gozlemci):
    """Concrete Observer: Bildirimi alan ve ekrana yazan öğrenci."""

    def __init__(self, ad: str):
        self.ad = ad

    def guncelle(self, ders_adi: str, bos_yer: int) -> None:
        print(f"  {self.ad} | {ders_adi} dersinde {bos_yer} boş yer var.")


class Ders:
    """Subject: Kontenjanı ve abone olan gözlemcileri yönetir."""

    def __init__(self, ad: str):
        self.ad = ad
        self._bos_yer = 0
        self._gozlemciler: list[Gozlemci] = []

    def abone_ekle(self, gozlemci: Gozlemci) -> None:
        # Aynı öğrenciye birden fazla bildirim gitmesini önle.
        if gozlemci not in self._gozlemciler:
            self._gozlemciler.append(gozlemci)

    def abone_cikar(self, gozlemci: Gozlemci) -> None:
        if gozlemci in self._gozlemciler:
            self._gozlemciler.remove(gozlemci)

    def _bildir(self) -> None:
        # Ders, her gözlemcinin bildirimi nasıl işlediğini bilmez.
        for gozlemci in self._gozlemciler.copy():
            gozlemci.guncelle(self.ad, self._bos_yer)

    def kontenjan_guncelle(self, yeni_bos_yer: int) -> None:
        if yeni_bos_yer < 0:
            raise ValueError("Boş yer sayısı negatif olamaz.")
        if yeni_bos_yer == self._bos_yer:
            return  # Durum değişmediği için bildirim gönderilmez.

        self._bos_yer = yeni_bos_yer
        self._bildir()


def main() -> None:
    ders = Ders("Yazılım Mimarisi")
    ayse = Ogrenci("Ayşe")
    emir = Ogrenci("Emir")

    ders.abone_ekle(ayse)
    ders.abone_ekle(emir)
    print("1. Ayşe ve Emir abone oldu. Boş yer sayısı 0'dan 2'ye çıktı.")
    ders.kontenjan_guncelle(2)

    ders.abone_cikar(emir)
    print("\n2. Emir abonelikten çıktı. Boş yer sayısı 2'den 1'e düştü.")
    ders.kontenjan_guncelle(1)

    print("\n3. Boş yer sayısı tekrar 1 olarak girildi.")
    ders.kontenjan_guncelle(1)


if __name__ == "__main__":
    main()