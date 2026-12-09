---
title: 关于NC系统redirect接口的sql注入漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: NC系统
published: '2024-12-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tm377f9Pb3RJB_8CtHQDjSIlEkOfjCRTXz2Qy32FKxRl5DsNkGwXKdpev57bMJxi9lEyGOk7LZNEhk5zq2XiSupk8bTzxTSaQmKFLMUZERWLz6TbBe8xhQ
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3link%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://cloud.tencent.com/developer/article/2443510
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BNC-warningDetailInfo%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-billadd_ctr-imageupload-billType-sqli.html
- https://cloud.tencent.com/developer/article/2443503
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3yerfile_down%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 关于NC系统redirect接口的sql注入漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tm377f9Pb3RJB_8CtHQDjSIlEkOfjCRTXz2Qy32FKxRl5DsNkGwXKdpev57bMJxi9lEyGOk7LZNEhk5zq2XiSupk8bTzxTSaQmKFLMUZERWLz6TbBe8xhQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：NC系统
- **收录日期**：2024-12-13
- **PoC 状态**：Not yet public

## 描述

NC系统的redirect接口存在sql注入漏洞，可窃取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3link%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-process%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://cloud.tencent.com/developer/article/2443510
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01110
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BNC-warningDetailInfo%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyou-nc-billadd_ctr-imageupload-billType-sqli.html
- https://cloud.tencent.com/developer/article/2443503
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3yerfile_down%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
