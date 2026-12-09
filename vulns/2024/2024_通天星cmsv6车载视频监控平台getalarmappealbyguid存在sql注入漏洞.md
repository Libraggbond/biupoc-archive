---
title: 通天星CMSV6车载视频监控平台getAlarmAppealByGuid存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 通天星CMSV6车载视频监控平台
published: '2024-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/8SURFSczAziCIEmvMoGm9WWCOShZamSHIxIaTflTA91b-hdNSBLRPiqB2NA4lhE7b3LpFfsPSxm-7Mm9nhCn_dN4txnwZ-hdTSuZbgRHEEKo8ZzDbH3nVLkHNE0Ye-CTBq8YvhMQtgKhfw
references:
- https://www.ddpoc.com/DVB-2024-7520.html
---

# 通天星CMSV6车载视频监控平台getAlarmAppealByGuid存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8SURFSczAziCIEmvMoGm9WWCOShZamSHIxIaTflTA91b-hdNSBLRPiqB2NA4lhE7b3LpFfsPSxm-7Mm9nhCn_dN4txnwZ-hdTSuZbgRHEEKo8ZzDbH3nVLkHNE0Ye-CTBq8YvhMQtgKhfw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通天星CMSV6车载视频监控平台
- **收录日期**：2024-07-17
- **PoC 状态**：Not yet public

## 描述

通天星CMSV6车载视频监控平台是东莞市通天星软件科技有限公司研发的监控平台，通天星CMSV6产品覆盖车载录像机、单兵录像机、网络监控摄像机、行驶记录仪等产品的视频综合平台。通天星科技应用于公交车车载、校车车载、大巴车车载、物流车载、油品运输车载、警车车载等公共交通视频监控，还应用在家居看护、商铺远程监控、私家车的行驶分享仪上等。通天星CMSV6车载视频监控平台getAlarmAppealByGuid存在SQL注入漏洞，可绕过权限访问控制进行sql注入，攻击者可以通过构造恶意的SQL语句，成功注入并执行恶意数据库操作，可能导致敏感信息泄露、数据库被篡改或其他严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7520.html
