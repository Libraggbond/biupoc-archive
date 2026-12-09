---
title: JeeSite 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: JeeSite
published: '2026-07-30 14:17:39'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KOw_DBdBoxcAdPUfXX9bqqblofD4OCNMvh96ICkI6QLnJeSA170q12B7S7W1xMRlHFig
references:
- https://github.com/thinkgem/jeesite/issues/490
- https://nvd.nist.gov/vuln/detail/CVE-2020-19229
- https://www.anquanke.com/post/id/244945
- https://blog.51cto.com/u_16099184/10223167
- https://blog.csdn.net/m0_67401660/article/details/123830605
- https://zhuanlan.zhihu.com/p/96645797
- http://www.yulegeyu.com/2021/06/19/JEESITE-V1-2-7-任意文件读取漏洞/
- https://feedly.com/cve/CVE-2020-19229
---

# JeeSite 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KOw_DBdBoxcAdPUfXX9bqqblofD4OCNMvh96ICkI6QLnJeSA170q12B7S7W1xMRlHFig) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：JeeSite
- **收录日期**：2026-07-30 14:17:39
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/thinkgem/jeesite/issues/490
- https://nvd.nist.gov/vuln/detail/CVE-2020-19229
- https://www.anquanke.com/post/id/244945
- https://blog.51cto.com/u_16099184/10223167
- https://blog.csdn.net/m0_67401660/article/details/123830605
- https://zhuanlan.zhihu.com/p/96645797
- http://www.yulegeyu.com/2021/06/19/JEESITE-V1-2-7-任意文件读取漏洞/
- https://feedly.com/cve/CVE-2020-19229
