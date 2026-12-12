# Формален пример за представяне на знания и дедуктивен извод в FOL

## 1. Дефиниране на езика и предметната област (FOL)

### Азбука на езика
* **Константи:** $\text{sue}$
* **Променливи:** $x$
* **Предикати (1-местни):** $\text{Student}(x)$, $\text{HardWorker}(x)$
* **Логически символи:** $\forall, \supset, \neg, \wedge, \vee$

### База от знания ($KB$) и Цел ($\alpha$)
* **Факт 1 ($\alpha_1$):** $\forall x [\text{Student}(x) \supset \text{HardWorker}(x)]$ *(Всеки студент е работохолик)*
* **Факт 2 ($\alpha_2$):** $\text{Student}(\text{sue})$ *(Сю е студентка)*
* **База от знания:** $KB = \{ \forall x [\text{Student}(x) \supset \text{HardWorker}(x)], \ \text{Student}(\text{sue}) \}$
* **Цел на извода ($\alpha$):** $\text{HardWorker}(\text{sue})$ *(Да се докаже, че $KB \models \text{HardWorker}(\text{sue})$)*

---

## 2. Преобразуване в Клаузна форма (КНФ)

За да докажем, че $KB \models \alpha$, прилагаме метода на резолюцията чрез опровержение: проверяваме дали множеството $S = \text{КНФ}(KB \cup \{\neg\alpha\})$ е **неудовлетворимо** ($S \models \text{FALSE}$).

### Стъпка 2.1: Отрицание на целта ($\neg\alpha$)
$$\neg\text{HardWorker}(\text{sue})$$

### Стъпка 2.2: Привеждане на формулите в КНФ
1. **Елиминиране на импликацията** чрез правилото $(\alpha \supset \beta) \equiv (\neg\alpha \vee \beta)$:
   $$\forall x [\neg\text{Student}(x) \vee \text{HardWorker}(x)]$$
2. **Премахване на квантора за всеобщност** ($\forall x$):
   $$\neg\text{Student}(x) \vee \text{HardWorker}(x)$$
3. **Записване като множество от клаузи ($S$):**
   * $C_1 = [\neg\text{Student}(x), \text{HardWorker}(x)]$
   * $C_2 = [\text{Student}(\text{sue})]$
   * $C_3 = [\neg\text{HardWorker}(\text{sue})]$

$$S = \{ [\neg\text{Student}(x), \text{HardWorker}(x)], \ [\text{Student}(\text{sue})], \ [\neg\text{HardWorker}(\text{sue})] \}$$

---

## 3. Резолютивен извод (First-Order Resolution)

Търсим редица от резолвенти $C_1, C_2, \dots, C_n$, която завършва с празната клауза $[]$ ($S \rightarrow []$).

1. **Изходни клаузи:**
   * $(1) \quad [\neg\text{Student}(x), \text{HardWorker}(x)] \in S$
   * $(2) \quad [\text{Student}(\text{sue})] \in S$
   * $(3) \quad [\neg\text{HardWorker}(\text{sue})] \in S$

2. **Резолюция на $(1)$ и $(3)$ по литерала $\text{HardWorker}$:**
   * **Унификация:** Намираме най-общ унификатор $\theta_1 = \{x / \text{sue}\}$, при който $\text{HardWorker}(x)\theta_1 = \text{HardWorker}(\text{sue})$.
   * **Изведена резолвента:**
     $$(4) \quad [\neg\text{Student}(\text{sue})]$$

3. **Резолюция на $(2)$ и $(4)$ по литерала $\text{Student}(\text{sue})$:**
   * **Унификация:** $\theta_2 = \emptyset$ (литералите са основни / *ground* и напълно комплементарни).
   * **Изведена резолвента:**
     $$(5) \quad []$$

---

## 4. Формално заключение

1. Достигнахме до празната клауза:
   $$S \rightarrow []$$
2. По теоремата за коректност и пълнота на резолюцията ($S \rightarrow [] \iff S \models []$):
   $$KB \cup \{\neg\text{HardWorker}(\text{sue})\} \models \text{FALSE}$$
3. Следователно множеството $KB \cup \{\neg\alpha\}$ е **неудовлетворимо** (*UNSATISFIABLE*), с което е доказано логическото следствие:
   $$KB \models \text{HardWorker}(\text{sue})$$