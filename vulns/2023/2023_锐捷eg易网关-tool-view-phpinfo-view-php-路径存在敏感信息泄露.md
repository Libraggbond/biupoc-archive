---
title: 锐捷EG易网关 tool/view/phpinfo.view.php 路径存在敏感信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: 锐捷
product: 锐捷EG易网关
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Bh0Ch92GggzDTAfr85kSMOF6cPQch4Wxo-LMuhtlmcM9PtC0vSWf_1E0VK9HQtaFQnTAdplPBZi6LXZuXt1Ob703mnZ2KJxxoEkA0kY0gKNW9DyXgFSeV0hNaPGVB_UYcJPyyg
references:
- https://stack.chaitin.com/vuldb/detail/aa93d245-6a32-467e-86ab-058bdb72ec15
---

# 锐捷EG易网关 tool/view/phpinfo.view.php 路径存在敏感信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Bh0Ch92GggzDTAfr85kSMOF6cPQch4Wxo-LMuhtlmcM9PtC0vSWf_1E0VK9HQtaFQnTAdplPBZi6LXZuXt1Ob703mnZ2KJxxoEkA0kY0gKNW9DyXgFSeV0hNaPGVB_UYcJPyyg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：锐捷EG易网关
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

EasyGate易网关是锐捷网络公司推出的一款解决当下网络出口难题的多业务综合网关产品。</p><p>锐捷EG易网关存在phpinfo.php信息泄露，会导致攻击者利用泄漏的敏感信息，获取网站服务器web路径，为进一步攻击提供帮助。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/aa93d245-6a32-467e-86ab-058bdb72ec15
