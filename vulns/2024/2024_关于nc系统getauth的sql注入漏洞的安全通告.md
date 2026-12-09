---
title: 关于NC系统getAuth的sql注入漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC
published: '2024-11-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MjKdLMyXG9wyMLG6MJDaU85EQ-CZfV8LIpQ4uqX5ns8zUslkkV_BrjQu4T9XsXHu8ZoAxF-s0fpPMfCU2fPtHXLID-ENNXIjjkMQWBe0Y2sa
references:
- https://mrxn.net/jswz/yonyou-nc-oncelogin-getAuth-sqli.html
- https://www.ufida168.com/case_detail/4634.html
- https://security.yonyou.com/
- https://mdr.skyeye.qianxin.com/forum/topic/48/articles?page=2
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
---

# 关于NC系统getAuth的sql注入漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MjKdLMyXG9wyMLG6MJDaU85EQ-CZfV8LIpQ4uqX5ns8zUslkkV_BrjQu4T9XsXHu8ZoAxF-s0fpPMfCU2fPtHXLID-ENNXIjjkMQWBe0Y2sa) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC
- **收录日期**：2024-11-19
- **PoC 状态**：Not yet public

## 描述

NC系统可利用getAuth接口实现SQL注入，可窃取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-oncelogin-getAuth-sqli.html
- https://www.ufida168.com/case_detail/4634.html
- https://security.yonyou.com/
- https://mdr.skyeye.qianxin.com/forum/topic/48/articles?page=2
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
