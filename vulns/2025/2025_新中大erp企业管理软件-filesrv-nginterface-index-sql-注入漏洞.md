---
title: 新中大ERP企业管理软件 /filesrv/NGInterface/Index SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: ''
product: 新中大ERP企业管理软件
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hoBBn-oVmnV4yosrtr5e2gHVR3Mu-rVm0OamwqyqMcKgP7pQOYMs3sizoEYdHj2xKolpmH9xFvIsbDV9GqS-02of6OpCx4zTa3raWbw91jIxCTVzPmbs4TF38m_YyKK3p9bu9u0
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B0%E4%B8%AD%E5%A4%A7ERP%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6/%E6%96%B0%E4%B8%AD%E5%A4%A7ERP%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6%20NGInterface%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://ddpoc.com/DVB-2024-7926.html
- https://github.com/hack007x/veil_poc
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/7
---

# 新中大ERP企业管理软件 /filesrv/NGInterface/Index SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hoBBn-oVmnV4yosrtr5e2gHVR3Mu-rVm0OamwqyqMcKgP7pQOYMs3sizoEYdHj2xKolpmH9xFvIsbDV9GqS-02of6OpCx4zTa3raWbw91jIxCTVzPmbs4TF38m_YyKK3p9bu9u0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：新中大ERP企业管理软件
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

新中大ERP企业管理软件是一款广泛应用于企业资源规划的管理系统。该软件的NGInterface接口存在SQL注入漏洞，攻击者可通过构造恶意请求利用该漏洞执行任意SQL命令。由于该漏洞利用方式为时间盲注，可能影响系统稳定性。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%96%B0%E4%B8%AD%E5%A4%A7ERP%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6/%E6%96%B0%E4%B8%AD%E5%A4%A7ERP%E4%BC%81%E4%B8%9A%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6%20NGInterface%20%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://ddpoc.com/DVB-2024-7926.html
- https://github.com/hack007x/veil_poc
- https://cn-sec.com/archives/tag/%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E/page/7
