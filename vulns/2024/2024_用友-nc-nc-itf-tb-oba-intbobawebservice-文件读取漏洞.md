---
title: 用友 NC /nc.itf.tb.oba.INtbOBAWebService 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 用友
product: 用友NC
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/d63Um0PIcWanqJYMcxhR7ZKRKTwK8oHckfORMBb1a-cHZeCWD0P3_pVhgFdV4YIovvDXWkvQ0zC3jz_iQCWKrSGZ7Nb13Z8BQHfBm6emDTTHqlu-5BSQng
references:
- https://bdziyi.com/66247/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
- https://mdr.skyeye.qianxin.com/forum/share/4588
- https://www.cnblogs.com/pa0fu/p/18269348
- https://bdziyi.com/author/1/page/1264/
- https://vip.mhtsec.com/author/1/page/14/
- https://zone.huoxian.cn/d/194-nc
---

# 用友 NC /nc.itf.tb.oba.INtbOBAWebService 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/d63Um0PIcWanqJYMcxhR7ZKRKTwK8oHckfORMBb1a-cHZeCWD0P3_pVhgFdV4YIovvDXWkvQ0zC3jz_iQCWKrSGZ7Nb13Z8BQHfBm6emDTTHqlu-5BSQng) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：用友NC
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

用友 NC 是用友网络科技股份有限公司开发的一款大型企业数字化平台。&nbsp;用友 NC /nc.itf.tb.oba.INtbOBAWebService 接口存在XML实体注入漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bdziyi.com/66247/
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://zhuanlan.zhihu.com/p/4249525215
- https://mdr.skyeye.qianxin.com/forum/share/4588
- https://www.cnblogs.com/pa0fu/p/18269348
- https://bdziyi.com/author/1/page/1264/
- https://vip.mhtsec.com/author/1/page/14/
- https://zone.huoxian.cn/d/194-nc
