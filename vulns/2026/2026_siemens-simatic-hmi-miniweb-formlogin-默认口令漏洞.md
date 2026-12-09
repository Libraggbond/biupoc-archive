---
title: Siemens SIMATIC HMI MiniWeb /FormLogin 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: Siemens SIMATIC HMI MiniWeb
published: '2026-04-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v3_RfSAXJ56eO8s0Bfmj9CS5P5_wpt-Tf7JMgxeRSJ8nk1d_Wm8KDE9Wwbqq7YGO7oFr0r1wZiupxgje9JZ-qznFeMI3eT2oPOPQcrg2iFZP2XlZ
references:
- https://pentest-tools.com/vulnerabilities-exploits/siemens-simatic-hmi-miniweb-default-login_27111
- https://s4e.io/tools/siemens-simatic-hmi-miniweb-default-login-detection-scanner
- https://medium.com/@biero-llagas/nuclei-template-for-cyber-physical-system-and-honeypot-detections-6cab308f2438
- https://dl.packetstormsecurity.net/papers/general/pt-winccflexible-secuirtyguide-beta-130116091046-phpapp02.pdf
---

# Siemens SIMATIC HMI MiniWeb /FormLogin 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v3_RfSAXJ56eO8s0Bfmj9CS5P5_wpt-Tf7JMgxeRSJ8nk1d_Wm8KDE9Wwbqq7YGO7oFr0r1wZiupxgje9JZ-qznFeMI3eT2oPOPQcrg2iFZP2XlZ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Siemens SIMATIC HMI MiniWeb
- **收录日期**：2026-04-10
- **PoC 状态**：Not yet public

## 描述

SIMATIC HMI（人机界面）是德国西门子（Siemens）公司开发的工业自动化触摸屏面板产品系列，为工业自动化系统提供操作员交互、过程可视化与控制功能。该产品内置MiniWeb轻量级Web服务器，支持通过浏览器远程监控和配置HMI面板，广泛应用于制造、流程工业、能源和基础设施等领域的工业过程监控与控制场景。Siemens SIMATIC HMI MiniWeb的 /FormLogin 接口存在默认口令漏洞，攻击者可利用预设的管理员账号和密码直接登录系统，远程监控和操控工业人机界面面板。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://pentest-tools.com/vulnerabilities-exploits/siemens-simatic-hmi-miniweb-default-login_27111
- https://s4e.io/tools/siemens-simatic-hmi-miniweb-default-login-detection-scanner
- https://medium.com/@biero-llagas/nuclei-template-for-cyber-physical-system-and-honeypot-detections-6cab308f2438
- https://dl.packetstormsecurity.net/papers/general/pt-winccflexible-secuirtyguide-beta-130116091046-phpapp02.pdf
