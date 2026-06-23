from abc import ABC, abstractmethod


class BaseLesson(ABC):
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code, title):
        self.lesson_code = lesson_code
        self.title = title
        self.__duration_minutes = 0

    @property
    def duration_minutes(self):
        return self.__duration_minutes

    def set_duration(self, minutes):
        if minutes <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )
        self.__duration_minutes = minutes

    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, value):
        self.__title = " ".join(value.strip().split()).upper()

    @abstractmethod
    def calculate_completion_score(self):
        pass

    @abstractmethod
    def update_content(self, new_data):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes + other.duration_minutes

    def __lt__(self, other):
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes < other.duration_minutes

    @staticmethod
    def validate_lesson_code(lesson_code):
        return lesson_code.startswith("LMS") and len(lesson_code) == 10

    @classmethod
    def update_base_points(cls, new_points):
        cls.base_completion_points = new_points


class VideoLesson(BaseLesson):
    def __init__(self, lesson_code, title, video_quality="1080p"):
        super().__init__(lesson_code, title)
        self.video_quality = video_quality
        self.view_count = 0

    def calculate_completion_score(self):
        return self.base_completion_points + self.duration_minutes * 0.5

    def update_content(self, new_data):
        self.video_quality = new_data

    def play_video(self):
        self.view_count += 1


class CodingChallenge(BaseLesson):
    def __init__(
        self,
        lesson_code,
        title,
        number_of_testcases=5,
        difficulty_multiplier=1.5,
    ):
        super().__init__(lesson_code, title)

        if number_of_testcases <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )

        self.number_of_testcases = number_of_testcases
        self.difficulty_multiplier = difficulty_multiplier

    def calculate_completion_score(self):
        return (
            self.base_completion_points
            * self.number_of_testcases
            * self.difficulty_multiplier
        )

    def update_content(self, new_data):
        if new_data <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )

        self.number_of_testcases = new_data


class HybridAssessment(VideoLesson, CodingChallenge):
    def __init__(
        self,
        lesson_code,
        title,
        video_quality="1080p",
        number_of_testcases=5,
        difficulty_multiplier=1.5,
    ):
        VideoLesson.__init__(self, lesson_code, title, video_quality)
        self.number_of_testcases = number_of_testcases
        self.difficulty_multiplier = difficulty_multiplier

    def calculate_completion_score(self):
        video_score = (
            self.base_completion_points + self.duration_minutes * 0.5
        )
        challenge_score = (
            self.number_of_testcases
            * self.difficulty_multiplier
            * self.base_completion_points
        )
        return video_score + challenge_score

    def update_content(self, new_data):
        if new_data <= 0:
            raise ValueError(
                "Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0"
            )

        self.number_of_testcases = new_data


class AWSS3StorageService:
    def upload_lesson(self, lesson):
        print(
            "[Hệ thống AWS S3]: Đang khởi tạo luồng băng thông kết nối tới LMS..."
        )
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(
            f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học {lesson.lesson_code} lên cụm máy chủ an toàn."
        )


class GoogleCloudStorageService:
    def upload_lesson(self, lesson):
        print("[Google Cloud]: Đang thiết lập kết nối...")
        print("Xác thực dịch vụ bằng Duck Typing thành công!")
        print(
            f"Đã upload bài học {lesson.lesson_code} thành công lên Google Cloud."
        )


def sync_to_cloud(cloud_service, lesson):
    try:
        cloud_service.upload_lesson(lesson)
    except AttributeError:
        print(
            "Dịch vụ lưu trữ đám mây không hợp lệ hoặc chưa ký kết chứng chỉ API liên thông"
        )