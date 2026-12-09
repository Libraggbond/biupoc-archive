---
title: 关于用友GRP-U8Cloud产品getBudgetReleaseProjectList及U8AppProxy及fbpm-modeler存在命令执行漏洞的安全通告
cve: ''
severity: 高危
type: ''
vendor: 用友
product: 用友GRP-U8Cloud
published: '2026-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E7JcSAQ83pGxUZWh1tFPg12LVjdNp5tIqvguFsZOep02NmS2GrbWK1fu4jLfCCBD6kc3XA7u7PEuWCJULaZtF7nMK-RIFLSZq-hXmn5YDpSGWP6Gcx1j39ogZJ8_Eyn7ovTDqxkX-UEs5c3qua1rKljSEGI8w23pqLmALeyLB3TxAToCKZVErgQ5ZzT7cKGvBoDioA
references:
- https://www.ufida168.com/support_detail/115.html
- https://cn-sec.com/archives/1859527.html
- https://github.com/gobysec/GobyVuls/blob/master/yongyou_GRP-U8_U8App_Proxy_Arbitrary_file_upload_vulnerability.md
- https://cn-sec.com/archives/2247771.html
- https://www.ufida168.com/support_detail/1719.html
- https://cn-sec.com/archives/1610011.html
- https://security.yonyou.com/#/noticeInfo
- https://blog.nsfocus.net/u8cloud-servicedispatcher/
- https://cn-sec.com/archives/4512741.html
- https://www.secrss.com/articles/83499
---

# 关于用友GRP-U8Cloud产品getBudgetReleaseProjectList及U8AppProxy及fbpm-modeler存在命令执行漏洞的安全通告

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E7JcSAQ83pGxUZWh1tFPg12LVjdNp5tIqvguFsZOep02NmS2GrbWK1fu4jLfCCBD6kc3XA7u7PEuWCJULaZtF7nMK-RIFLSZq-hXmn5YDpSGWP6Gcx1j39ogZJ8_Eyn7ovTDqxkX-UEs5c3qua1rKljSEGI8w23pqLmALeyLB3TxAToCKZVErgQ5ZzT7cKGvBoDioA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：用友GRP-U8Cloud
- **收录日期**：2026-07-17
- **PoC 状态**：Not yet public

## 描述

GRP-U8Cloud产品下xxx/getBudgetReleaseProjectList接口、U8AppProxy接口存在前台sql注入导致命令执行漏洞、fbpm-modeler/process-api/xxx存在无条件远程命令执行漏洞，攻击者通过精心伪造的拼接入参，可以获得一定范围内的服务器权限，存在安全风险。通过改造停用相关功能，对入参进行严格的校验，以及对SQL执行参数进行预编译等方式，解决以上的命令执行漏洞，降低相关的安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ufida168.com/support_detail/115.html
- https://cn-sec.com/archives/1859527.html
- https://github.com/gobysec/GobyVuls/blob/master/yongyou_GRP-U8_U8App_Proxy_Arbitrary_file_upload_vulnerability.md
- https://cn-sec.com/archives/2247771.html
- https://www.ufida168.com/support_detail/1719.html
- https://cn-sec.com/archives/1610011.html
- https://security.yonyou.com/#/noticeInfo
- https://blog.nsfocus.net/u8cloud-servicedispatcher/
- https://cn-sec.com/archives/4512741.html
- https://www.secrss.com/articles/83499
