from trie import Trie

class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        # Перевірка на коректність вхідних даних
        if not isinstance(pattern, str):
             raise TypeError("Pattern must be a string")

        # Отримуємо всі слова з Trie
        all_words = []
        self._collect(self.root, "", all_words)

        # Рахуємо слова, що мають заданий суфікс
        count = 0
        for word in all_words:
            if word.endswith(pattern):
                count += 1
        return count

    def has_prefix(self, prefix) -> bool:
        # Перевірка на коректність вхідних даних
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")

        # Починаємо пошук з кореня
        current_node = self.root
        for char in prefix:
            # Якщо символу немає серед дітей поточного вузла — префікс не знайдено
            if char not in current_node.children:
                return False
            # Переходимо до наступного вузла
            current_node = current_node.children[char]
        
        # Якщо цикл завершився успішно, значить префікс існує
        return True

    # Допоміжний метод для збору всіх слів
    def _collect(self, node, current_prefix, result_list):
        if node.value is not None: # Якщо вузол є кінцем слова
            result_list.append(current_prefix)
        
        for char, next_node in node.children.items():
            self._collect(next_node, current_prefix + char, result_list)

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat
    
    print("Всі тести пройдено успішно!")