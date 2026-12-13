;;; ============================================================================
;;; Soda Pop Expert System - Knowledge Base (CLIPS)
;;; Based on: "What should I drink? Soda Pop Edition"
;;;
;;; Architecture compliance:
;;; - All domain templates, symbols, and inference rules live strictly here.
;;; - Zero UI text or hardcoded interface strings (stored in resources/texts.json).
;;; - Zero if-then-else / loops operating on domain data (all decisions in LHS).
;;; - Zero static drink database / deffacts (conclusions produced by rules).
;;; - Zero artificial control facts or salience abuse (context-driven dialog).
;;; ============================================================================

(deftemplate user-answer
   (slot attribute (type SYMBOL))
   (slot value (type SYMBOL)))

(deftemplate current-question
   (slot attribute (type SYMBOL))
   (multislot allowed-values (type SYMBOL))
   (slot selection-mode (type SYMBOL) (allowed-symbols single multiple) (default single)))

(deftemplate recommendation
   (slot drink (type SYMBOL))
   (slot category (type SYMBOL)))

;;; ============================================================================
;;; Cleanup rule: remove answered current-question once user-answer is asserted
;;; ============================================================================

(defrule clear-answered-question
   ?q <- (current-question (attribute ?attr))
   (user-answer (attribute ?attr))
   =>
   (retract ?q))

;;; ============================================================================
;;; QUESTION RULES (Context-driven dialog based on accumulated domain facts)
;;; ============================================================================

(defrule ask-in-mexico
   (not (user-answer (attribute in-mexico)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute in-mexico)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-pwn-noobs
   (user-answer (attribute in-mexico) (value no))
   (not (user-answer (attribute pwn-noobs)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute pwn-noobs)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-on-diet
   (user-answer (attribute in-mexico) (value no))
   (user-answer (attribute pwn-noobs) (value no))
   (not (user-answer (attribute on-diet)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute on-diet)
              (allowed-values yes no)
              (selection-mode single))))

;;; --- Diet branch ---

(defrule ask-ostentatious
   (user-answer (attribute on-diet) (value yes))
   (not (user-answer (attribute ostentatious)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute ostentatious)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-need-boost
   (user-answer (attribute on-diet) (value yes))
   (user-answer (attribute ostentatious) (value no))
   (not (user-answer (attribute need-boost)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute need-boost)
              (allowed-values yes no)
              (selection-mode single))))

;;; --- Non-diet branch ---

(defrule ask-animated
   (user-answer (attribute on-diet) (value no))
   (not (user-answer (attribute animated)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute animated)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-juggalo
   (user-answer (attribute on-diet) (value no))
   (user-answer (attribute animated) (value no))
   (not (user-answer (attribute juggalo)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute juggalo)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-aftertaste-of-dirt
   (user-answer (attribute animated) (value no))
   (user-answer (attribute juggalo) (value no))
   (not (user-answer (attribute aftertaste-of-dirt)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute aftertaste-of-dirt)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-tay-zonday
   (user-answer (attribute juggalo) (value no))
   (user-answer (attribute aftertaste-of-dirt) (value no))
   (not (user-answer (attribute tay-zonday)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute tay-zonday)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-in-brazil
   (user-answer (attribute aftertaste-of-dirt) (value no))
   (user-answer (attribute tay-zonday) (value no))
   (not (user-answer (attribute in-brazil)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute in-brazil)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-on-the-dole
   (user-answer (attribute tay-zonday) (value no))
   (user-answer (attribute in-brazil) (value no))
   (not (user-answer (attribute on-the-dole)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute on-the-dole)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-flux-capacitor
   (user-answer (attribute in-brazil) (value no))
   (user-answer (attribute on-the-dole) (value no))
   (not (user-answer (attribute flux-capacitor)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute flux-capacitor)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-bubble-gum
   (user-answer (attribute on-the-dole) (value no))
   (user-answer (attribute flux-capacitor) (value no))
   (not (user-answer (attribute bubble-gum)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute bubble-gum)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-all-nighter
   (user-answer (attribute flux-capacitor) (value no))
   (user-answer (attribute bubble-gum) (value no))
   (not (user-answer (attribute all-nighter)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute all-nighter)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-shopping-at-tesco
   (user-answer (attribute bubble-gum) (value no))
   (user-answer (attribute all-nighter) (value no))
   (not (user-answer (attribute shopping-at-tesco)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute shopping-at-tesco)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-at-picnic
   (user-answer (attribute all-nighter) (value no))
   (user-answer (attribute shopping-at-tesco) (value no))
   (not (user-answer (attribute at-picnic)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute at-picnic)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-can-buy-regional
   (user-answer (attribute shopping-at-tesco) (value no))
   (user-answer (attribute at-picnic) (value no))
   (not (user-answer (attribute can-buy-regional)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute can-buy-regional)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-tyler-perry
   (user-answer (attribute at-picnic) (value no))
   (user-answer (attribute can-buy-regional) (value no))
   (not (user-answer (attribute tyler-perry)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute tyler-perry)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-want-root-beer
   (user-answer (attribute can-buy-regional) (value no))
   (user-answer (attribute tyler-perry) (value no))
   (not (user-answer (attribute want-root-beer)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute want-root-beer)
              (allowed-values yes no)
              (selection-mode single))))

;;; --- Root beer sub-branch ---

(defrule ask-care-about-quality
   (user-answer (attribute want-root-beer) (value yes))
   (not (user-answer (attribute care-about-quality)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute care-about-quality)
              (allowed-values yes no)
              (selection-mode single))))

;;; --- Non-root-beer branch ---

(defrule ask-tummy-ache
   (user-answer (attribute tyler-perry) (value no))
   (user-answer (attribute want-root-beer) (value no))
   (not (user-answer (attribute tummy-ache)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute tummy-ache)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-care-about-hfcs
   (user-answer (attribute want-root-beer) (value no))
   (user-answer (attribute tummy-ache) (value no))
   (not (user-answer (attribute care-about-hfcs)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute care-about-hfcs)
              (allowed-values yes no)
              (selection-mode single))))

;;; --- HFCS sub-branch ---

(defrule ask-care-about-taste
   (user-answer (attribute care-about-hfcs) (value yes))
   (not (user-answer (attribute care-about-taste)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute care-about-taste)
              (allowed-values yes no)
              (selection-mode single))))

;;; --- Standard soda branch ---

(defrule ask-enjoy-cherry
   (user-answer (attribute tummy-ache) (value no))
   (user-answer (attribute care-about-hfcs) (value no))
   (not (user-answer (attribute enjoy-cherry)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute enjoy-cherry)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-tolerate-caffeine
   (user-answer (attribute care-about-hfcs) (value no))
   (user-answer (attribute enjoy-cherry) (value no))
   (not (user-answer (attribute tolerate-caffeine)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute tolerate-caffeine)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-carry-backpack
   (user-answer (attribute enjoy-cherry) (value no))
   (user-answer (attribute tolerate-caffeine) (value yes))
   (not (user-answer (attribute carry-backpack)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute carry-backpack)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-tastebuds-sing
   (user-answer (attribute tolerate-caffeine) (value yes))
   (user-answer (attribute carry-backpack) (value no))
   (not (user-answer (attribute tastebuds-sing)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute tastebuds-sing)
              (allowed-values yes no)
              (selection-mode single))))

(defrule ask-simpler-days
   (user-answer (attribute carry-backpack) (value no))
   (user-answer (attribute tastebuds-sing) (value no))
   (not (user-answer (attribute simpler-days)))
   (not (current-question))
   (not (recommendation))
   =>
   (assert (current-question
              (attribute simpler-days)
              (allowed-values yes no)
              (selection-mode single))))

;;; ============================================================================
;;; RECOMMENDATION RULES (Production rules deriving final conclusions)
;;; ============================================================================

(defrule recommend-mexico
   (user-answer (attribute in-mexico) (value yes))
   =>
   (assert (recommendation (drink jarritos) (category mexican))))

(defrule recommend-gamer
   (user-answer (attribute in-mexico) (value no))
   (user-answer (attribute pwn-noobs) (value yes))
   =>
   (assert (recommendation (drink mountain-dew-code-red) (category gamer)))
   (assert (recommendation (drink bawls-guarana) (category gamer)))
   (assert (recommendation (drink jolt-cola) (category gamer)))
   (assert (recommendation (drink mello-yello) (category gamer))))

(defrule recommend-diet-ostentatious
   (user-answer (attribute on-diet) (value yes))
   (user-answer (attribute ostentatious) (value yes))
   =>
   (assert (recommendation (drink diet-rite) (category diet-specialty)))
   (assert (recommendation (drink zevia) (category diet-specialty)))
   (assert (recommendation (drink blue-sky-organic) (category diet-specialty)))
   (assert (recommendation (drink diet-hansens) (category diet-specialty))))

(defrule recommend-diet-no-boost
   (user-answer (attribute on-diet) (value yes))
   (user-answer (attribute ostentatious) (value no))
   (user-answer (attribute need-boost) (value no))
   =>
   (assert (recommendation (drink diet-barqs) (category diet-caffeine-free)))
   (assert (recommendation (drink fresca) (category diet-caffeine-free)))
   (assert (recommendation (drink diet-aw) (category diet-caffeine-free)))
   (assert (recommendation (drink diet-7up-cherry) (category diet-caffeine-free)))
   (assert (recommendation (drink sprite-zero) (category diet-caffeine-free))))

(defrule recommend-diet-boost
   (user-answer (attribute on-diet) (value yes))
   (user-answer (attribute ostentatious) (value no))
   (user-answer (attribute need-boost) (value yes))
   =>
   (assert (recommendation (drink diet-coke-lime) (category diet-caffeinated)))
   (assert (recommendation (drink diet-coke-cherry) (category diet-caffeinated)))
   (assert (recommendation (drink diet-dr-pepper) (category diet-caffeinated)))
   (assert (recommendation (drink diet-pepsi) (category diet-caffeinated)))
   (assert (recommendation (drink coca-cola-zero) (category diet-caffeinated))))

(defrule recommend-animated
   (user-answer (attribute on-diet) (value no))
   (user-answer (attribute animated) (value yes))
   =>
   (assert (recommendation (drink cactus-cooler) (category animated)))
   (assert (recommendation (drink buzz-cola) (category animated)))
   (assert (recommendation (drink slurm) (category animated))))

(defrule recommend-juggalo
   (user-answer (attribute animated) (value no))
   (user-answer (attribute juggalo) (value yes))
   =>
   (assert (recommendation (drink faygo) (category juggalo))))

(defrule recommend-dirt-aftertaste
   (user-answer (attribute juggalo) (value no))
   (user-answer (attribute aftertaste-of-dirt) (value yes))
   =>
   (assert (recommendation (drink diet-pepsi-jazz) (category novelty))))

(defrule recommend-tay-zonday
   (user-answer (attribute aftertaste-of-dirt) (value no))
   (user-answer (attribute tay-zonday) (value yes))
   =>
   (assert (recommendation (drink cherry-chocolate-diet-dr-pepper) (category novelty))))

(defrule recommend-brazil
   (user-answer (attribute tay-zonday) (value no))
   (user-answer (attribute in-brazil) (value yes))
   =>
   (assert (recommendation (drink guarana-antarctica) (category brazilian))))

(defrule recommend-on-the-dole
   (user-answer (attribute in-brazil) (value no))
   (user-answer (attribute on-the-dole) (value yes))
   =>
   (assert (recommendation (drink generic-store-soda) (category budget))))

(defrule recommend-flux-capacitor
   (user-answer (attribute on-the-dole) (value no))
   (user-answer (attribute flux-capacitor) (value yes))
   =>
   (assert (recommendation (drink tab) (category retro)))
   (assert (recommendation (drink hubba-bubba-soda) (category retro)))
   (assert (recommendation (drink crystal-pepsi) (category retro)))
   (assert (recommendation (drink coca-cola-blak) (category retro))))

(defrule recommend-bubble-gum
   (user-answer (attribute flux-capacitor) (value no))
   (user-answer (attribute bubble-gum) (value yes))
   =>
   (assert (recommendation (drink inca-kola) (category bubble-gum))))

(defrule recommend-all-nighter
   (user-answer (attribute bubble-gum) (value no))
   (user-answer (attribute all-nighter) (value yes))
   =>
   (assert (recommendation (drink vault) (category high-caffeine)))
   (assert (recommendation (drink pepsi-max) (category high-caffeine)))
   (assert (recommendation (drink red-bull-cola) (category high-caffeine)))
   (assert (recommendation (drink josta) (category high-caffeine))))

(defrule recommend-tesco
   (user-answer (attribute all-nighter) (value no))
   (user-answer (attribute shopping-at-tesco) (value yes))
   =>
   (assert (recommendation (drink qibla-cola) (category uk-specialty))))

(defrule recommend-picnic
   (user-answer (attribute shopping-at-tesco) (value no))
   (user-answer (attribute at-picnic) (value yes))
   =>
   (assert (recommendation (drink country-time-lemonade) (category picnic)))
   (assert (recommendation (drink squirt) (category picnic)))
   (assert (recommendation (drink dads-root-beer) (category picnic)))
   (assert (recommendation (drink sunkist) (category picnic))))

(defrule recommend-regional
   (user-answer (attribute at-picnic) (value no))
   (user-answer (attribute can-buy-regional) (value yes))
   =>
   (assert (recommendation (drink pennsylvania-dutch-birch-beer) (category regional)))
   (assert (recommendation (drink moxie) (category regional)))
   (assert (recommendation (drink ale-8-one) (category regional)))
   (assert (recommendation (drink dublin-dr-pepper) (category regional)))
   (assert (recommendation (drink cheerwine) (category regional))))

(defrule recommend-tyler-perry
   (user-answer (attribute can-buy-regional) (value no))
   (user-answer (attribute tyler-perry) (value yes))
   =>
   (assert (recommendation (drink welchs-grape) (category fruity)))
   (assert (recommendation (drink fanta-grape) (category fruity)))
   (assert (recommendation (drink big-red) (category fruity)))
   (assert (recommendation (drink orange-crush) (category fruity)))
   (assert (recommendation (drink hawaiian-punch) (category fruity)))
   (assert (recommendation (drink fanta-orange) (category fruity))))

(defrule recommend-root-beer-standard
   (user-answer (attribute want-root-beer) (value yes))
   (user-answer (attribute care-about-quality) (value no))
   =>
   (assert (recommendation (drink aw-root-beer) (category root-beer-standard)))
   (assert (recommendation (drink barqs-root-beer) (category root-beer-standard)))
   (assert (recommendation (drink mug-root-beer) (category root-beer-standard))))

(defrule recommend-root-beer-craft
   (user-answer (attribute want-root-beer) (value yes))
   (user-answer (attribute care-about-quality) (value yes))
   =>
   (assert (recommendation (drink virgils-root-beer) (category root-beer-craft)))
   (assert (recommendation (drink dr-browns-root-beer) (category root-beer-craft)))
   (assert (recommendation (drink abita-root-beer) (category root-beer-craft)))
   (assert (recommendation (drink thomas-kemper-root-beer) (category root-beer-craft)))
   (assert (recommendation (drink ibc-root-beer) (category root-beer-craft)))
   (assert (recommendation (drink sprecher-root-beer) (category root-beer-craft))))

(defrule recommend-ginger-ale
   (user-answer (attribute want-root-beer) (value no))
   (user-answer (attribute tummy-ache) (value yes))
   =>
   (assert (recommendation (drink canada-dry-ginger-ale) (category ginger-ale)))
   (assert (recommendation (drink seagrams-ginger-ale) (category ginger-ale)))
   (assert (recommendation (drink schweppes-ginger-ale) (category ginger-ale)))
   (assert (recommendation (drink vernors-ginger-ale) (category ginger-ale)))
   (assert (recommendation (drink blenheim-ginger-ale) (category ginger-ale))))

(defrule recommend-hfcs-no-taste
   (user-answer (attribute care-about-hfcs) (value yes))
   (user-answer (attribute care-about-taste) (value no))
   =>
   (assert (recommendation (drink pepsi-throwback) (category cane-sugar-mainstream)))
   (assert (recommendation (drink mountain-dew-throwback) (category cane-sugar-mainstream)))
   (assert (recommendation (drink hansens-natural) (category cane-sugar-mainstream))))

(defrule recommend-hfcs-good-taste
   (user-answer (attribute care-about-hfcs) (value yes))
   (user-answer (attribute care-about-taste) (value yes))
   =>
   (assert (recommendation (drink mexican-coca-cola) (category cane-sugar-craft)))
   (assert (recommendation (drink jones-soda) (category cane-sugar-craft)))
   (assert (recommendation (drink boylan-bottling) (category cane-sugar-craft))))

(defrule recommend-cherry
   (user-answer (attribute care-about-hfcs) (value no))
   (user-answer (attribute enjoy-cherry) (value yes))
   =>
   (assert (recommendation (drink coca-cola-cherry) (category cherry)))
   (assert (recommendation (drink cherry-7up) (category cherry)))
   (assert (recommendation (drink coca-cola-black-cherry-vanilla) (category cherry)))
   (assert (recommendation (drink dr-pepper-cherry-vanilla) (category cherry))))

(defrule recommend-caffeine-free
   (user-answer (attribute enjoy-cherry) (value no))
   (user-answer (attribute tolerate-caffeine) (value no))
   =>
   (assert (recommendation (drink bubble-up) (category caffeine-free)))
   (assert (recommendation (drink sprite) (category caffeine-free)))
   (assert (recommendation (drink dr-browns-cel-ray) (category caffeine-free)))
   (assert (recommendation (drink sierra-mist) (category caffeine-free)))
   (assert (recommendation (drink seven-up) (category caffeine-free))))

(defrule recommend-backpack
   (user-answer (attribute tolerate-caffeine) (value yes))
   (user-answer (attribute carry-backpack) (value yes))
   =>
   (assert (recommendation (drink pepsi-blue) (category backpack)))
   (assert (recommendation (drink pibb-xtra) (category backpack)))
   (assert (recommendation (drink sunkist-aw-float) (category backpack)))
   (assert (recommendation (drink mountain-dew) (category backpack))))

(defrule recommend-tastebuds-sing
   (user-answer (attribute carry-backpack) (value no))
   (user-answer (attribute tastebuds-sing) (value yes))
   =>
   (assert (recommendation (drink stewarts-fountain-classics) (category fountain-classic))))

(defrule recommend-simpler-days
   (user-answer (attribute tastebuds-sing) (value no))
   (user-answer (attribute simpler-days) (value yes))
   =>
   (assert (recommendation (drink coca-cola-classic) (category classic)))
   (assert (recommendation (drink nehi) (category classic)))
   (assert (recommendation (drink rc-cola) (category classic)))
   (assert (recommendation (drink pepsi) (category classic))))

(defrule recommend-modern-classics
   (user-answer (attribute tastebuds-sing) (value no))
   (user-answer (attribute simpler-days) (value no))
   =>
   (assert (recommendation (drink dr-pepper) (category modern-classic)))
   (assert (recommendation (drink vanilla-coke) (category modern-classic)))
   (assert (recommendation (drink aw-cream-soda) (category modern-classic))))
