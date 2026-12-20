from collections import defaultdict
from dataclasses import dataclass
from operator import itemgetter


@dataclass
class Language:
    """Язык программирования (Класс 1)."""
    id: int
    name: str


@dataclass
class Tool:
    """Средство разработки (Класс 2, сторона «много»)."""
    id: int
    name: str
    price: int      # количественный признак (цена лицензии)
    lang_id: int    # для связи один-ко-многим


@dataclass
class LangTool:
    """Связь многие-ко-многим (Язык — Средство разработки)."""
    lang_id: int
    tool_id: int


def group_by_language(tools):
    """Группировка средств разработки по коду языка (1:M)."""
    groups = defaultdict(list)
    for tool in tools:
        groups[tool.lang_id].append(tool)
    return groups


def task_d1(languages, tools):
    """Д1: средства разработки на «Studio» и их языки (связь 1:M)."""
    groups = group_by_language(tools)
    return [
        (tool.name, lang.name)
        for lang in languages
        for tool in groups[lang.id]
        if tool.name.endswith('Studio')
    ]


def task_d2(languages, tools):
    """Д2: языки в порядке убывания средней цены средств разработки (1:M)."""
    groups = group_by_language(tools)
    averages = []
    for lang in languages:
        lang_tools = groups[lang.id]
        if lang_tools:
            average = round(sum(t.price for t in lang_tools) / len(lang_tools), 2)
            averages.append((lang.name, average))
    return sorted(averages, key=itemgetter(1), reverse=True)


def task_d3(languages, tools, links):
    """Д3: средства разработки для языков на «А» по связи многие-ко-многим."""
    names = {tool.id: tool.name for tool in tools}
    by_language = defaultdict(list)
    for link in links:
        if link.tool_id in names:
            by_language[link.lang_id].append(names[link.tool_id])
    return {
        lang.name: by_language[lang.id]
        for lang in languages
        if lang.name.startswith('А')  # русская «А»
    }


def main():
    languages = [
        Language(1, 'Python'),
        Language(2, 'Java'),
        Language(3, 'Ассемблер'),
        Language(4, 'Ада'),
        Language(5, 'C++'),
    ]

    tools = [
        Tool(1, 'PyCharm', 10000, 1),
        Tool(2, 'IntelliJ IDEA', 15000, 2),
        Tool(3, 'Visual Studio', 20000, 5),
        Tool(4, 'Android Studio', 0, 2),
        Tool(5, 'Eclipse', 0, 2),
        Tool(6, 'Code::Blocks', 0, 5),
        Tool(7, 'GNAT Studio', 0, 4),
    ]

    links = [
        LangTool(1, 1),  # Python — PyCharm
        LangTool(1, 2),  # Python — IntelliJ IDEA
        LangTool(2, 2),  # Java — IntelliJ IDEA
        LangTool(2, 3),  # Java — Visual Studio
        LangTool(2, 4),  # Java — Android Studio
        LangTool(2, 5),  # Java — Eclipse
        LangTool(3, 6),  # Ассемблер — Code::Blocks
        LangTool(4, 7),  # Ада — GNAT Studio
        LangTool(4, 3),  # Ада — Visual Studio
        LangTool(5, 3),  # C++ — Visual Studio
        LangTool(5, 6),  # C++ — Code::Blocks
    ]

    print('Задание Д1')
    print(task_d1(languages, tools))
    print('\nЗадание Д2')
    print(task_d2(languages, tools))
    print('\nЗадание Д3')
    print(task_d3(languages, tools, links))


if __name__ == '__main__':
    main()
