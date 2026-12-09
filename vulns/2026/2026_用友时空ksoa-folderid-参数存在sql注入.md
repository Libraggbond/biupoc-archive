---
title: 用友时空KSOA folderid 参数存在sql注入
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友时空KSOA
published: '2026-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3wmC_rK9IqL1vmYn4AG07UIOiJx7tg8s0MyBqSwCzElvwKxCgJZbYFmtkDi2oVA_WZoLPXjKCrte7O1BT0Zf6AekZDTuQEEyabI
references:
- https://www.ddpoc.com/DVB-2026-10848.html
- https://ddpoc.com/DVB-2024-8103.html
- https://zhuanlan.zhihu.com/p/658151338
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-imagefield%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17775843.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3fillKP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17684767.html
- https://cn-sec.com/archives/3005447.html
---

# 用友时空KSOA folderid 参数存在sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3wmC_rK9IqL1vmYn4AG07UIOiJx7tg8s0MyBqSwCzElvwKxCgJZbYFmtkDi2oVA_WZoLPXjKCrte7O1BT0Zf6AekZDTuQEEyabI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友时空KSOA
- **收录日期**：2026-02-12
- **PoC 状态**：Not yet public

## 描述

应用程序通过“folderid”的HTTP GET参数接受不受信任的输入，并直接将其串接到后端SQL查询中，无需适当的验证或参数化

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-10848.html
- https://ddpoc.com/DVB-2024-8103.html
- https://zhuanlan.zhihu.com/p/658151338
- https://github.com/zan8in/wy876-POC/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA-imagefield%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17775843.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8B%E6%97%B6%E7%A9%BAKSOA%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3fillKP.jsp%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17684767.html
- https://cn-sec.com/archives/3005447.html
