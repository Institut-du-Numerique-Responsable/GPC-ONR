# Guide de contribution et Certificat d'Origine (DCO)

Merci de l'intérêt que vous portez aux projets open source de l'Institut du Numérique Responsable (INR). Pour maintenir la transparence et la sécurité juridique de nos projets, nous demandons à tous les contributeurs d'accepter le Certificat d'Origine du Développeur (DCO).

> **Double authentification (2FA) obligatoire.** L'INR la demande à tous les membres et collaborateurs de ses dépôts, et la recommande à toute personne qui contribue. Activez-la sur votre compte GitHub : [mode d'emploi](https://docs.github.com/fr/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication).

## 1. Comment contribuer ?

Toute contribution (correction de bug, nouvelle fonctionnalité, documentation) doit suivre les étapes suivantes :

1.  **Forkez** le dépôt.
2.  **Créez une branche** pour votre modification.
3.  Effectuez vos modifications en suivant les **standards de code** du projet.
4.  **Signez vos commits** (voir section 3 ci-dessous).
5.  Soumettez une **Pull Request**.

### Traductions

Les pages du site traduites portent le suffixe de leur langue : `docs/faq.en.md`, `docs/faq.de.md`. Si vous modifiez une page française, adaptez aussi ses deux traductions.

Les classeurs anglais et allemands se construisent à partir des classeurs français. Pour corriger une traduction, modifiez `langues/en.json` ou `langues/de.json`, puis lancez `python scripts/build_langues.py`. Si vous changez un texte des classeurs français, traduisez-le aussi dans ces deux fichiers : le script signale les textes sans traduction et la validation de la pull request échoue.

## 2. Certificat d'origine du développeur (DCO)

Version 1.1 Copyright (C) 2004, 2006 La Fondation Linux et ses contributeurs.

En apportant une contribution à ce projet, je certifie que :

a) La contribution a été créée en tout ou en partie par moi-même et j’ai le droit de la soumettre sous la licence open source indiquée dans le fichier ; ou bien

b) La contribution est basée sur un travail antérieur qui, à ma connaissance, est couvert par une licence open source appropriée et j’ai le droit, en vertu de cette licence, de soumettre ce travail avec des modifications, qu’il ait été créé en tout ou en partie par moi, sous la même licence open source (sauf si je suis autorisé à le soumettre sous une licence différente), comme indiqué dans le fichier ; ou  

c) La contribution m’a été fournie directement par une autre personne qui a certifié (a), (b) ou (c) et je ne l’ai pas modifiée.  

d) Je comprends et accepte que ce projet et la contribution sont publics et qu’un enregistrement de la contribution (y compris toutes les informations personnelles que je soumets avec elle, y compris ma signature) est conservé indéfiniment et peut être redistribué conformément à ce projet ou à la (aux) licence·s open source concernée·s.

## 3. Comment signer votre accord ?

Pour confirmer votre acceptation du certificat ci-dessus, vous devez ajouter une ligne "Signed-off-by" à la fin de chaque message de commit.

### Utilisation de la ligne de commande

Utilisez l'option `-s` lors de vos commits :

```bash
git commit -s -m "Description de ma contribution"
```

Cela ajoutera automatiquement la mention suivante à votre message :
`Signed-off-by: Votre Nom <votre.email@exemple.com>`

> [!NOTE]
> Nous n'acceptons pas les Pull Requests dont les commits ne sont pas signés. Si vous avez oublié de signer vos commits, vous pouvez utiliser `git commit --amend -s` pour le dernier commit ou un rebase interactif pour les précédents.

## 4. Usage de l'IA

Vous avez utilisé un outil d'IA pour préparer une issue, une pull request ou une analyse (audit, rapport, résultat de scan) ? Indiquez dans la description :

- l'outil et le modèle, avec sa version, par exemple « Claude Code, Claude Opus 5.6 » ou « Ollama, qwen3-coder 30B » ;
- son rôle : recherche, rédaction, code, traduction ou analyse ;
- ce que vous avez relu ou testé vous-même.

Sans IA, écrivez « aucune ». Vous restez responsable du contenu que vous proposez. Citez l'outil dans la description, sans l'ajouter comme auteur ou coauteur des commits.
