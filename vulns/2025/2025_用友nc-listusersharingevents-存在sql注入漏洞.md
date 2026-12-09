---
title: 用友NC listUserSharingEvents 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-07-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vq6jlUTPGojnq8o3zuDwGJ4zZb3woEfPlRXLlNIhegIC58hufUyv6vYeWV-xzTF9MY5Z3fyLqgXtVbYN_-Q3-CpK_laDLh7z3FpBtLXhMA
references:
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://www.cnblogs.com/0day-li/p/19007070
- https://cn-sec.com/archives/4569273.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-oacoSchedulerEvents%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://security.zone.ci/e/tags/?tagname=%E7%94%A8%E5%8F%8Bnc
---

# 用友NC listUserSharingEvents 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vq6jlUTPGojnq8o3zuDwGJ4zZb3woEfPlRXLlNIhegIC58hufUyv6vYeWV-xzTF9MY5Z3fyLqgXtVbYN_-Q3-CpK_laDLh7z3FpBtLXhMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-07-30
- **PoC 状态**：Not yet public

## 描述

用友NC listUserSharingEvents 存在SQL注入漏洞，攻击者可以利用该漏洞获取数据库敏感信息，进而控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://www.cnblogs.com/0day-li/p/19007070
- https://cn-sec.com/archives/4569273.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-oacoSchedulerEvents%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://security.zone.ci/e/tags/?tagname=%E7%94%A8%E5%8F%8Bnc
