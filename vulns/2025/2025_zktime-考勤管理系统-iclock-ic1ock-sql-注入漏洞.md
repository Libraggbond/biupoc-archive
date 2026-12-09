---
title: ZKTime 考勤管理系统 /iclock/ic1ock SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI,HW-2025
vendor: ''
product: ZKTime考勤管理系统
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kkE-0lOgtshe89Va5ao6MP8Fdt7eLKzMRI_trIhQeI8VU184eJdsf8e4MYZKQVKy5f6OZupj-CUHVgFizlwSPbjLg9JwP2aNO5TfiDFXKW4x
references:
- https://ddpoc.com/DVB-2024-7993.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-47677
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/tag/sql%E6%B3%A8%E5%85%A5/page/42
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://www.tutusec.com/page/4?orderby=views
- https://feedly.com/cve/vendors/zkteco
- https://stack.watch/product/zkteco/
- https://thehackernews.com/2024/06/zkteco-biometric-system-found.html
---

# ZKTime 考勤管理系统 /iclock/ic1ock SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kkE-0lOgtshe89Va5ao6MP8Fdt7eLKzMRI_trIhQeI8VU184eJdsf8e4MYZKQVKy5f6OZupj-CUHVgFizlwSPbjLg9JwP2aNO5TfiDFXKW4x) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI,HW-2025
- **影响产品**：ZKTime考勤管理系统
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

ZKTime 时间精细化管理平台以时间管理作为专业管理方向，环绕六大维度，结合时间、计算、存储三大互联网应用核心要素，以多模态BioCV、物联感知技术和连接能力融入软硬件，为企业带来高安全、实人化、高效率、智慧规范的全新的组织运营管控体验,三者结合提高平台的企业管理实力，最终实现企业/单位的精细化运营管理。由于该应用对前端传入的SQL查询字符串未进行有效过滤，直接拼接进入SQL语句中，造成SQL注入，攻击者可利用SQL注入获取管理员账号，或直接写入webshell，从而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-7993.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-47677
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://cn-sec.com/archives/tag/sql%E6%B3%A8%E5%85%A5/page/42
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://www.tutusec.com/page/4?orderby=views
- https://feedly.com/cve/vendors/zkteco
- https://stack.watch/product/zkteco/
- https://thehackernews.com/2024/06/zkteco-biometric-system-found.html
