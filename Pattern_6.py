from abc import ABC, abstractmethod

# Абстрактный класс сервиса
class ThirdPartyYouTubeLib(ABC):
    @abstractmethod
    def list_videos(self):
        pass

    @abstractmethod
    def get_video_info(self, video_id):
        pass

    @abstractmethod
    def download_video(self, video_id):
        pass

# Конкретный запрос в YouTube
class ThirdPartyYouTubeClass(ThirdPartyYouTubeLib):
    def list_videos(self):
        print("YouTube : Получение списка видео ")
        return ["Video1", "Video2", "Video3"]

    def get_video_info(self, video_id):
        print(f"YouTube : Получение инфо о видео {video_id}...")
        return f"Данные о видео {video_id}"

    def download_video(self, video_id):
        print(f"YouTube : Скачивание видео {video_id} на диск...")

#Класс-прокси (Заместитель) с  кешированием
class CachedYouTubeClass(ThirdPartyYouTubeLib):
    def __init__(self, service: ThirdPartyYouTubeLib):
        self._service = service
        self._list_cache = None
        self._video_cache = {}
        self.need_reset = False

    def list_videos(self):
        if self._list_cache is None or self.need_reset:
            self._list_cache = self._service.list_videos()
        else:
            print("Proxy: Возвращаем список видео из КЭША.")
        return self._list_cache

    def get_video_info(self, video_id):
        if video_id not in self._video_cache or self.need_reset:
            self._video_cache[video_id] = self._service.get_video_info(video_id)
        else:
            print(f"Proxy: Возвращаем инфо о {video_id} из КЭША.")
        return self._video_cache[video_id]

    def download_video(self, video_id):
        print(f"Proxy: Проверка наличия файла {video_id}...")
        return self._service.download_video(video_id)

#Класс менеджера
class YouTubeManager:
    def __init__(self, service: ThirdPartyYouTubeLib):
        self._service = service

    def render_video_page(self, video_id):
        info = self._service.get_video_info(video_id)
        print(f"GUI: Отображаем страницу видео: {info}")

    def render_list_panel(self):
        v_list = self._service.list_videos()
        print(f"GUI: Отображаем список превью: {v_list}")

    def react_on_user_input(self, video_id):
        self.render_list_panel()
        self.render_video_page(video_id)

#Старт приложения
if __name__ == "__main__":
    real_service = ThirdPartyYouTubeClass()
    proxy = CachedYouTubeClass(real_service)
    manager = YouTubeManager(proxy)

    print("--- Первый запуск (запросы уйдут в сеть YouTube) ---")
    manager.react_on_user_input("vid_1")

    print("\n--- Второй запуск (данные возьмутся из кеша Proxy) ---")
    manager.react_on_user_input("vid_1")