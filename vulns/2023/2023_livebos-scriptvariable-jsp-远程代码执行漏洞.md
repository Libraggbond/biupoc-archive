---
title: LiveBos ScriptVariable.jsp 远程代码执行漏洞
cve: ''
severity: 严重
type: 权限绕过,代码执行
vendor: ''
product: LiveBos ScriptVariable
published: '2023-08-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MFRcl7QUVqTg-A73fQfFg7oXXEHnQgg11RhR4-ealBWOzxyZs6-CRCOPWrTRQ0U-t1H6arUa-8hNbOS60WMgsa6kmiatDYrtbti1Jl0V
references:
- https://gobysec.net/updates#LiveBos
---

# LiveBos ScriptVariable.jsp 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MFRcl7QUVqTg-A73fQfFg7oXXEHnQgg11RhR4-ealBWOzxyZs6-CRCOPWrTRQ0U-t1H6arUa-8hNbOS60WMgsa6kmiatDYrtbti1Jl0V) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：权限绕过,代码执行
- **影响产品**：LiveBos ScriptVariable
- **收录日期**：2023-08-12
- **PoC 状态**：Not yet public

## 描述

LiveBOS 灵动业务架构平台，是面向对象的业务支撑平台与建模工具，在 LiveBOS 支持下，用户只需要基于业务和管理的层面，而非技术的层面来理解、设计、构架和集成企业的信息系统（基于业务层面是指开发人员只需描述企业的组织机构、业务流程、业务信息、业务资源、业务逻辑、业务事件等业务内容，而不考虑技术层面的东西），就可以实现各类基于WEB的高层次信息化应用。LiveBos 存在远程代码执行漏洞，攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#LiveBos
