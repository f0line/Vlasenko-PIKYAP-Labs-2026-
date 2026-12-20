import unittest

from rk2 import Language, Tool, LangTool, task_d1, task_d2, task_d3


class TestRK2(unittest.TestCase):
    def setUp(self):
        self.languages = [
            Language(1, 'Ада'),        # на «А»
            Language(2, 'Python'),
            Language(3, 'Ассемблер'),  # на «А», без средств разработки
        ]
        self.tools = [
            Tool(10, 'GNAT Studio', 4000, 1),
            Tool(20, 'Studio Code', 6001, 1),  # «Studio» не в конце — не подходит для Д1
            Tool(25, 'Ada IDE', 0, 1),
            Tool(30, 'PyCharm', 8000, 2),
        ]

    def test_d1_tool_suffix(self):
        result = task_d1(self.languages, self.tools)
        self.assertEqual(result, [('GNAT Studio', 'Ада')])

    def test_d2_average_descending(self):
        result = task_d2(self.languages, self.tools)
        # Ада: (4000 + 6001 + 0) / 3 = 3333.666... -> 3333.67
        self.assertEqual(result, [('Python', 8000.0), ('Ада', 3333.67)])

    def test_d3_language_prefix(self):
        links = [
            LangTool(1, 30),  # Ада — PyCharm
            LangTool(1, 10),  # Ада — GNAT Studio
            LangTool(2, 30),  # Python — не на «А», исключается
            LangTool(3, 99),  # несуществующее средство — игнорируется
        ]
        result = task_d3(self.languages, self.tools, links)
        self.assertEqual(result, {'Ада': ['PyCharm', 'GNAT Studio'], 'Ассемблер': []})


if __name__ == '__main__':
    unittest.main()
