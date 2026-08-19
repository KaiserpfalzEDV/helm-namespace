# HELM-NAMESPACE - namespace management made easy

> What man is a man who does not make the world better.
>
> -- Balian, Kingdom of Heaven

## Abstract

This project is a helm chart to manage namespaces in a kubernetes cluster.
It is designed to be used in combination with an OIDC UMA provider to manage access to the namespaces. The chart will create a namespace for each user and assign the user as the owner of the namespace. The chart will also create a role and role binding for the user to manage the namespace.
Please check the [default values.yml](./helm/values.yaml) for the configuration options.

## License
The license for the software is LGPL 3.0 or newer. 


## Architecture

tl;dr (ok, only the bullshit bingo words):
- Every line of code not written is bug free!


## A note from the author
I'm working on another project that can be found on github [(HELM-NAMESPACE)](https://github.com/klenkes74/HELM-NAMESPACE). And while
developing that piece of software I ran on the blocker not being able to nicely handle OIDC UMA. I looked around and
found no library to abstract away UMA from my code. So I decided to write one.

If someone is interested in getting it faster, we may team up. I'm open for that. But be warned: I want to do it 
_right_. So no short cuts to get faster. And be prepared for some basic discussions about the architecture or software 
design :-).

---
Bensheim, 2026-08-19
