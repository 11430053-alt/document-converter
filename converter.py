from abc import ABC, abstractmethod

class Converter(ABC):
    """
    所有文件轉換器的抽象基底類別（翻譯官執照規定）
    """

    @abstractmethod
    def convert(self, input_data: str) -> str:
        """
        將輸入的字串資料轉換為目標格式的字串。
        子類別『必須』自己實作細節，否則 Python 會報錯。
        """
        pass

    @property
    @abstractmethod
    def supported_formats(self) -> tuple[str, str]:
        """
        回傳一個元組 (來源格式, 目標格式)，例如 ("json", "toml")。
        子類別『必須』實作這個屬性（掛上語言狗牌）。
        """
        pass

    def __repr__(self) -> str:
        """
        當我們在程式中印出這個物件時，系統自動幫忙印出漂亮的自我介紹名片。
        """
        return f"{self.__class__.__name__}({self.supported_formats[0]} -> {self.supported_formats[1]})"

    def __eq__(self, other: object) -> bool:
        """
        定義兩個轉換器什麼時候算『相等』。
        只要對方也是 Converter，而且我們處理的格式配對一模一樣，就能當作替身（視為相等）。
        """
        if not isinstance(other, Converter):
            return False
        return self.supported_formats == other.supported_formats