---
title: 用友NC及NC Cloud系统 lfw接口 JNDI注入漏洞
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: 用友
product: 用友NC
published: '2024-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cUmi1DZdaD8Qy4PvL-t7KPP0eKJiv2J0TxoU92HXZEkpawmK4nbuPfR-OvcG1VROGxRBw_xJ41jLSkiB-7jD-tvsx3Rpugkgzaf7qUIArg
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FregisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/18013576
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
- https://cn-sec.com/archives/2212473.html
- https://rivers.chaitin.cn/blog/cq94eap0lnechd24358g
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://cn-sec.com/archives/2739693.html
- https://www.ddpoc.com/poc/DVB-2023-4933.html
---

# 用友NC及NC Cloud系统 lfw接口 JNDI注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cUmi1DZdaD8Qy4PvL-t7KPP0eKJiv2J0TxoU92HXZEkpawmK4nbuPfR-OvcG1VROGxRBw_xJ41jLSkiB-7jD-tvsx3Rpugkgzaf7qUIArg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：用友NC
- **收录日期**：2024-04-29
- **PoC 状态**：Not yet public

## 描述

用友NC及NC Cloud系统lfw接口JNDI注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9FregisterServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8JNDI%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/spmonkey/p/18013576
- https://mrxn.net/jswz/yonyou-ncc-LfwFileUploadServlet-rce.html
- https://cn-sec.com/archives/2212473.html
- https://rivers.chaitin.cn/blog/cq94eap0lnechd24358g
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/oa/%E7%94%A8%E5%8F%8B-NC-Cloud-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CNVD-C-2023-76801.md
- https://cn-sec.com/archives/2739693.html
- https://www.ddpoc.com/poc/DVB-2023-4933.html
