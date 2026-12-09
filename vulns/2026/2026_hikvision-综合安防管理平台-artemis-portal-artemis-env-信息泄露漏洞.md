---
title: HIKVISION 综合安防管理平台 /artemis-portal/artemis/env 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: hikvision
product: HIKVISION
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3y147YVZnY6KfaKKHoWq-nUiou4neTxV4F_-68MohnO-mAwhrado_e65G9NfC7gKDPypUL-k-6tb0v48cHfFgpMjVHKs_m1_usYyp8NgmbCNtyc9wJjCMmBxU2y-sK7A5C7SS46xvw
references:
- https://github.com/ibaiw/2023Hvv/blob/main/HiKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20env%20%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/poc/detail/3459
- https://blog.csdn.net/qq_37113223/article/details/135734224
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HiKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20env%20%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.html
- https://www.saury.net/2759.html
- https://cn-sec.com/archives/2987630.html
- https://cn-sec.com/archives/2243689.html
- https://github.com/zan8in/pocwiki/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
---

# HIKVISION 综合安防管理平台 /artemis-portal/artemis/env 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3y147YVZnY6KfaKKHoWq-nUiou4neTxV4F_-68MohnO-mAwhrado_e65G9NfC7gKDPypUL-k-6tb0v48cHfFgpMjVHKs_m1_usYyp8NgmbCNtyc9wJjCMmBxU2y-sK7A5C7SS46xvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：HIKVISION
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

HIKVISION Artemis（海康威视安防管理平台）是杭州海康威视数字技术股份有限公司面向安防监控领域推出的综合安防管理平台，广泛应用于平安城市、智能交通、智慧园区等场景。该平台 /artemis-portal/artemis/env 接口存在信息泄露漏洞，攻击者可获取系统敏感配置信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ibaiw/2023Hvv/blob/main/HiKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20env%20%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://stack.chaitin.com/poc/detail/3459
- https://blog.csdn.net/qq_37113223/article/details/135734224
- https://peiqi.wgpsec.org/wiki/iot/HIKVISION/HiKVISION%20%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%20env%20%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.html
- https://www.saury.net/2759.html
- https://cn-sec.com/archives/2987630.html
- https://cn-sec.com/archives/2243689.html
- https://github.com/zan8in/pocwiki/blob/main/%E6%B5%B7%E5%BA%B7%E5%A8%81%E8%A7%86%E7%BB%BC%E5%90%88%E5%AE%89%E9%98%B2%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2.md
