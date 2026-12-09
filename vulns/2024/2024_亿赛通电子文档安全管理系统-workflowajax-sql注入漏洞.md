---
title: 亿赛通电子文档安全管理系统 workflowAjax SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 亿赛通电子文档安全管理系统
published: '2024-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-u4lb904CEbfq1T77K_uGrD-R4vzpK0ltSwsklTYQI24r44kBMeEGpO-VhHAv2umukSZqqn982j5nWLKNwenrdsqeLd-bU49SPF8_wgmakEDADUR7dNFFuQFtmAQYso
references:
- https://www.yingjikeji.cn/sys-nd/714.html
- https://www.ddpoc.com/DVB-2024-8625.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNoticeAjax%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2441247
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25582
- https://cn-sec.com/archives/2444805.html
---

# 亿赛通电子文档安全管理系统 workflowAjax SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-u4lb904CEbfq1T77K_uGrD-R4vzpK0ltSwsklTYQI24r44kBMeEGpO-VhHAv2umukSZqqn982j5nWLKNwenrdsqeLd-bU49SPF8_wgmakEDADUR7dNFFuQFtmAQYso) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：亿赛通电子文档安全管理系统
- **收录日期**：2024-12-17
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.yingjikeji.cn/sys-nd/714.html
- https://www.ddpoc.com/DVB-2024-8625.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%BF%E8%B5%9B%E9%80%9A%E7%94%B5%E5%AD%90%E6%96%87%E6%A1%A3%E5%AE%89%E5%85%A8%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FNoticeAjax%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2441247
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-25582
- https://cn-sec.com/archives/2444805.html
