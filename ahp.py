class AHP:
    def __init__(self, criteria: dict, alternatives: dict):
        self.criteria = list(criteria.values())
        self.criteria_names = list(criteria.keys())
        self.alternatives = list(alternatives.values())
        self.alternatives_names = list(alternatives.keys())

    def solve(self):
        # Формуємо матриці
        criteria_matr = self.__form_criteria_matr()
        alternatives_matrs = self.__form_alternatives_matrs()

        # Перевіряємо узгодженість для всіх матриць
        if not self.__check_matr_consistency(criteria_matr):
            print(criteria_matr)
            return Exception()

        for matr in alternatives_matrs:
            if not self.__check_matr_consistency(matr):
                print(matr)
                return Exception()

        # Нормалізуємо усі матриці
        count_matrs = len(alternatives_matrs)
        criteria_matr = self.__normalize_matr(criteria_matr)

        for i in range(0, count_matrs):
            alternatives_matrs[i] = self.__normalize_matr(alternatives_matrs[i])

        # Обчислюємо усереднені значення кожної матриці
        avg_criteria_weight = self.__get_avg_vector(criteria_matr)
        avg_alternatives_vectors = []

        for i in range(0, count_matrs):
            avg_alternatives_vectors.append(self.__get_avg_vector(alternatives_matrs[i]))

        count_alternatives = len(self.alternatives)

        solutions = {}
        solution = {}
        for i in range(0, count_alternatives):
            solution[self.alternatives_names[i]] = 0

        for i in range(0, count_matrs):
            for j in range(0, count_alternatives):
                solution[self.alternatives_names[j]] += avg_criteria_weight[i] * avg_alternatives_vectors[i][j]

        solutions["Результат за всіма критеріями"] = solution

        for i in range(0, count_matrs):
            solution = {}
            for j in range(0, count_alternatives):
                solution[self.alternatives_names[j]] = avg_alternatives_vectors[i][j]

            solutions["Результат за критерієм - " + self.criteria_names[i]] = solution

        return solutions

    def __form_criteria_matr(self):
        matr = []
        count = len(self.criteria)

        # Створюємо матрицю попарних порівнянь
        for i in range(0, count):
            row = []
            for j in range(0, count):
                if i == j:
                    row.append(1)
                else:
                    row.append(self.criteria[i] / self.criteria[j])

            matr.append(row)

        return matr

    def __form_alternatives_matrs(self):
        matrs = []
        count_criteria = len(self.criteria)

        for i in range(0, count_criteria):
            count_alternatives = len(self.alternatives)
            matr = []
            for j in range(0, count_alternatives):
                row = []
                for k in range(0, count_alternatives):
                    if j == k:
                        row.append(1)
                    else:
                        row.append(self.alternatives[j][i] / self.alternatives[k][i])

                matr.append(row)

            matrs.append(matr)

        return matrs

    def __normalize_matr(self, matr: list):
        size = len(matr)
        sums = [0] * size

        # Знаходимо суми по стовпцях
        for i in range(0, size):
            for j in range(0, size):
                sums[j] += matr[i][j]

        # Нормалізуємо матрицю
        for i in range(0, size):
            for j in range(0, size):
                matr[i][j] /= sums[j]

        return matr

    def __get_avg_vector(self, norm_matr: list):
        size = len(norm_matr)
        vector = [0] * size

        for i in range(0, size):
            for j in range(0, size):
                vector[i] += norm_matr[i][j]

        for i in range(0, size):
            vector[i] /= size

        return vector

    def __check_matr_consistency(self, matr: list):
        n = len(matr)

        if n <= 2:
            return True

        norm_matr = self.__normalize_matr(matr)
        avg_vector = self.__get_avg_vector(norm_matr)
        vector = []

        for i in range(0, len(matr)):
            value = 0
            for j in range(0, len(matr)):
                value += matr[i][j] * avg_vector[j]

            vector.append(value)

        n_max = sum(vector)
        ci = (n_max - n) / (n - 1)
        ri = 1.98 * (n - 2) / n

        return ci / ri < 0.1
