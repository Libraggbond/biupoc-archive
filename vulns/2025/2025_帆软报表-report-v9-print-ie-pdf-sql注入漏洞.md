---
title: 帆软报表 /report/v9/print/ie/pdf SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 帆软
product: 帆软FineReport报表
published: '2025-07-01 19:29:15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mSpVvPGS-BWtIK9bWSiD8ugLDzG1aP_2VO37qmi-bfqzxhim_S6ls-Mrn5veeA9jrATlGurZqSQwpiniTaIVCK6KRdcIvH_7fAStZar4yA
references:
- https://help.fanruan.com/finereport/doc-view-4833.html
- https://www.cnblogs.com/cwkiller/p/18999458
- https://cn-sec.com/archives/4848403.html
- https://cn-sec.com/archives/4848550.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E5%B8%86%E8%BD%AFFineReport%E6%8A%A5%E8%A1%A8%20ReportServer%20SQL%E6%B3%A8%E5%85%A5getshell.md
- https://starmap.dbappsecurity.com.cn/info/6253
- https://cn-sec.com/archives/3008988.html
- https://idocdown.com/app/articles/blogs/detail/18078
- https://blog.csdn.net/LiangYueSec/article/details/140658260
- https://github.com/zan8in/wy876-POC/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8/%E5%B8%86%E8%BD%AF%E7%B3%BB%E7%BB%9FReportServer%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4RCE.md
---

# 帆软报表 /report/v9/print/ie/pdf SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mSpVvPGS-BWtIK9bWSiD8ugLDzG1aP_2VO37qmi-bfqzxhim_S6ls-Mrn5veeA9jrATlGurZqSQwpiniTaIVCK6KRdcIvH_7fAStZar4yA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：帆软FineReport报表
- **收录日期**：2025-07-01 19:29:15
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://help.fanruan.com/finereport/doc-view-4833.html
- https://www.cnblogs.com/cwkiller/p/18999458
- https://cn-sec.com/archives/4848403.html
- https://cn-sec.com/archives/4848550.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E5%B8%86%E8%BD%AFFineReport%E6%8A%A5%E8%A1%A8%20ReportServer%20SQL%E6%B3%A8%E5%85%A5getshell.md
- https://starmap.dbappsecurity.com.cn/info/6253
- https://cn-sec.com/archives/3008988.html
- https://idocdown.com/app/articles/blogs/detail/18078
- https://blog.csdn.net/LiangYueSec/article/details/140658260
- https://github.com/zan8in/wy876-POC/blob/main/%E5%B8%86%E8%BD%AF%E6%8A%A5%E8%A1%A8/%E5%B8%86%E8%BD%AF%E7%B3%BB%E7%BB%9FReportServer%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E%E5%AF%BC%E8%87%B4RCE.md
