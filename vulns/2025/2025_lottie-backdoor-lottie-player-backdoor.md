---
title: 'lottie-backdoor: Lottie Player - Backdoor'
cve: ''
severity: 高危
type: ''
vendor: ''
product: lottie
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/backdoor/lottie-backdoor.yaml
biupoc_url: https://poc.biu.life/ti/Nk8gp4NH59DlBjS3t50i2kcMFSRhhxWG18eOeipzV4q937_dUf2DYyhAIryl5RpPu6RMYlVjU58
references:
- https://github.com/projectdiscovery/nuclei-templates/issues/11117
- https://www.reversinglabs.com/blog/differential-analysis-raises-red-flags-over-lottiefiles-lottie-player
- https://thehackernews.com/2024/10/lottiefiles-issues-warning-about.html
- https://cycode.com/blog/lottie-web-player-malicious-package/
- https://lottiefiles.com/blog/inside-lottiefiles/resolution-of-security-incident-with-lottiefiles-lottie-player-package
- https://github.com/LottieFiles/lottie-player/issues/254
- https://decrypt.co/289284/animation-tool-lottie-player-hit-by-supply-chain-attack-causes-723k-bitcoin-theft
- https://forum.lottiefiles.com/t/the-problem-of-someone-elses-popup-appearing/6470
---

# lottie-backdoor: Lottie Player - Backdoor

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nk8gp4NH59DlBjS3t50i2kcMFSRhhxWG18eOeipzV4q937_dUf2DYyhAIryl5RpPu6RMYlVjU58) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：lottie
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Detectes vulnerable compormised version of lottie-player JS Library that were compormised with a Web3 wallet pop-up backdoor.

## PoC

```yaml
id: lottie-backdoor

info:
  name: Lottie Player - Backdoor
  author: nagli-wiz
  severity: critical
  description: |
    Detectes vulnerable compormised version of lottie-player JS Library that were compormised with a Web3 wallet pop-up backdoor.
  reference:
    - https://github.com/LottieFiles/lottie-player/issues/254
    - https://x.com/galnagli/status/1851779972639363076
  tags: cdn,lottie-player,backdoor,malware,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    redirects: true
    max-redirects: 1

    matchers:
      - type: word
        words:
          - 'lottie-player@2.0.5'
          - 'lottie-player@2.0.6'
          - 'lottie-player@2.0.7'
# digest: 4a0a004730450221008acfa709732b509541b39f2ece994de5e369a38a83114d0391c257b2122f7ad702206fe451b03b1eb2d011d43e7f53f53317eb18107e199fc4071bbd04a76698f049:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_lottie-backdoor-lottie-player-backdoor.yaml`](../../pocs/2025/2025_lottie-backdoor-lottie-player-backdoor.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/backdoor/lottie-backdoor.yaml
- https://github.com/projectdiscovery/nuclei-templates/issues/11117
- https://www.reversinglabs.com/blog/differential-analysis-raises-red-flags-over-lottiefiles-lottie-player
- https://thehackernews.com/2024/10/lottiefiles-issues-warning-about.html
- https://cycode.com/blog/lottie-web-player-malicious-package/
- https://lottiefiles.com/blog/inside-lottiefiles/resolution-of-security-incident-with-lottiefiles-lottie-player-package
- https://github.com/LottieFiles/lottie-player/issues/254
- https://decrypt.co/289284/animation-tool-lottie-player-hit-by-supply-chain-attack-causes-723k-bitcoin-theft
- https://forum.lottiefiles.com/t/the-problem-of-someone-elses-popup-appearing/6470
