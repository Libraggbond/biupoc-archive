---
title: 全程云OA /OA/HMS/QCHMS.asmx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 全程云OA
published: '2025-12-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v9h9sHLflgzojLkrPQjkKjuCrSieDR2CRQUA7dy234CvW5ZY5wdF4dtO7WagCuVP2AzGVpJwswDoXp0AvR9W3oHXQa12kl0
references:
- https://ddpoc.com/DVB-2024-7370.html
- https://www.h3c.com/cn/d_202408/2257879_30003_0.htm
- https://github.com/hackoadmin/POC2/blob/main/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA-svc.asmxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3413747.html
- https://cn-sec.com/archives/2373418.html
- https://zone.ci/e/tags/?tagname=sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
- https://ddpoc.com/DVB-2024-8437.html
---

# 全程云OA /OA/HMS/QCHMS.asmx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v9h9sHLflgzojLkrPQjkKjuCrSieDR2CRQUA7dy234CvW5ZY5wdF4dtO7WagCuVP2AzGVpJwswDoXp0AvR9W3oHXQa12kl0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：全程云OA
- **收录日期**：2025-12-19
- **PoC 状态**：Not yet public

## 描述

全程云 OA 系统中的 / OA/HMS/QCHMS.asmx 接口存在 SQL 注入漏洞。该接口未对用户输入参数进行严格的过滤和验证，直接将用户输入拼接到 SQL 查询语句中执行，导致攻击者可通过构造恶意 SQL 代码获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-7370.html
- https://www.h3c.com/cn/d_202408/2257879_30003_0.htm
- https://github.com/hackoadmin/POC2/blob/main/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA-svc.asmxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3413747.html
- https://cn-sec.com/archives/2373418.html
- https://zone.ci/e/tags/?tagname=sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E
- https://ddpoc.com/DVB-2024-8437.html
