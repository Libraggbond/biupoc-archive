---
title: 西软云XMS /XopServerRS/rest/futurehotel/query XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,两高一弱2025
vendor: ''
product: 西软云XMS
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1Y2lIn0D1PazQ1dWs7731-GbloOXywBoUx4ubu2wNNFKMaqtLBrfg_56JluHnYUA9x-s7czXFzB-_VGBdK3hVjA1VNMXGA8ZTIKTK_yPeuAsVzylGoHE_Ge3Osj2-nWPR8BTEZHRlJs
references:
- https://blog.csdn.net/cobra_cobra/article/details/136406452
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS-futurehotel-query%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36334672/article/details/136449713
- https://www.ddpoc.com/DVB-2024-6309.html
- https://blog.csdn.net/qq_36334672/article/details/136450129
- https://www.cnblogs.com/Domren/articles/18801804
- https://wenku.csdn.net/answer/z7sr45e54b
---

# 西软云XMS /XopServerRS/rest/futurehotel/query XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1Y2lIn0D1PazQ1dWs7731-GbloOXywBoUx4ubu2wNNFKMaqtLBrfg_56JluHnYUA9x-s7czXFzB-_VGBdK3hVjA1VNMXGA8ZTIKTK_yPeuAsVzylGoHE_Ge3Osj2-nWPR8BTEZHRlJs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,两高一弱2025
- **影响产品**：西软云XMS
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

西软云XMS是一款面向酒店行业的管理系统，提供全面的酒店管理解决方案。系统的 /XopServerRS/rest/futurehotel/query 接口存在 XML 外部实体注入漏洞，攻击者可以通过构造恶意的 XML 数据包，利用该漏洞读取服务器上的敏感文件或执行其他恶意操作，可能导致信息泄露和系统安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/cobra_cobra/article/details/136406452
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%A5%BF%E8%BD%AF%E4%BA%91/%E8%A5%BF%E8%BD%AF%E4%BA%91XMS-futurehotel-query%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36334672/article/details/136449713
- https://www.ddpoc.com/DVB-2024-6309.html
- https://blog.csdn.net/qq_36334672/article/details/136450129
- https://www.cnblogs.com/Domren/articles/18801804
- https://wenku.csdn.net/answer/z7sr45e54b
