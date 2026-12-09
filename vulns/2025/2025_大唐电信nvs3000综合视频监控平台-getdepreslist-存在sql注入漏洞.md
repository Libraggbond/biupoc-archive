---
title: 大唐电信NVS3000综合视频监控平台 getDepResList 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 大唐电信NVS3000综合视频监控平台
published: '2025-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ahI10ScX0WSZuZ_OxcZrjcdNngIF9lZReD7L2PHMNv1U72LACtV1tWsDP0ZGH3F6e3nVMmmmS8TaFrYNHxlrkpXWEF6NE6LyVq4ZQCLJR8arpFgbYj4CTnPXmTMMSjzN1zC-uCIH1ba2Ug
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A7%E5%94%90%E7%94%B5%E4%BF%A1/%E5%A4%A7%E5%94%90%E7%94%B5%E4%BF%A1NVS3000%E7%BB%BC%E5%90%88%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0getDepResList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://security.bnu.edu.cn/ldgg/118965.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%94%90%E7%94%B5%E4%BF%A1/%E5%A4%A7%E5%94%90%E7%94%B5%E4%BF%A1NVS3000%E7%BB%BC%E5%90%88%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0getDepResList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://wiki.shikangsi.com/profile/924/
- https://wiki.shikangsi.com/list/all/?page=93
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://www.gitlink.org.cn/dnrops/wy876_POC
---

# 大唐电信NVS3000综合视频监控平台 getDepResList 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ahI10ScX0WSZuZ_OxcZrjcdNngIF9lZReD7L2PHMNv1U72LACtV1tWsDP0ZGH3F6e3nVMmmmS8TaFrYNHxlrkpXWEF6NE6LyVq4ZQCLJR8arpFgbYj4CTnPXmTMMSjzN1zC-uCIH1ba2Ug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：大唐电信NVS3000综合视频监控平台
- **收录日期**：2025-12-17
- **PoC 状态**：Not yet public

## 描述

大唐电信NVS3000综合视频监控平台 getDepResList 存在SQL注入漏洞，攻击者可通过构造恶意请求获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A7%E5%94%90%E7%94%B5%E4%BF%A1/%E5%A4%A7%E5%94%90%E7%94%B5%E4%BF%A1NVS3000%E7%BB%BC%E5%90%88%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0getDepResList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://security.bnu.edu.cn/ldgg/118965.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%A4%A7%E5%94%90%E7%94%B5%E4%BF%A1/%E5%A4%A7%E5%94%90%E7%94%B5%E4%BF%A1NVS3000%E7%BB%BC%E5%90%88%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0getDepResList%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://wiki.shikangsi.com/profile/924/
- https://wiki.shikangsi.com/list/all/?page=93
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://www.gitlink.org.cn/dnrops/wy876_POC
