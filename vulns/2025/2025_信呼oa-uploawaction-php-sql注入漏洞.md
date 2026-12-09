---
title: 信呼OA uploawAction.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 信呼OA
published: '2025-04-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7f9fszv-CntIsKo4Q8_H8m6wJsRIgDJ0ABoYJh9PFVSsAwWZji4cGMHuLd4-XAZUA_XeGJYhEFgjsVxkGjtH92U8xx4
references:
- https://www.secevery.com/toBugInfo?id=1914581189316624386
- https://github.com/Nriver/wy876-POC/blob/main/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E5%8A%9E%E5%85%AC%E7%B3%BB%E7%BB%9F%E5%90%8E%E5%8F%B0uploadAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.sohu.com/a/897179143_121124365
- https://cloud.tencent.com/developer/article/2651910
- https://github.com/kk12-30/2025hvv
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
---

# 信呼OA uploawAction.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7f9fszv-CntIsKo4Q8_H8m6wJsRIgDJ0ABoYJh9PFVSsAwWZji4cGMHuLd4-XAZUA_XeGJYhEFgjsVxkGjtH92U8xx4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：信呼OA
- **收录日期**：2025-04-22
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1914581189316624386
- https://github.com/Nriver/wy876-POC/blob/main/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E5%8A%9E%E5%85%AC%E7%B3%BB%E7%BB%9F%E5%90%8E%E5%8F%B0uploadAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5.md
- https://www.sohu.com/a/897179143_121124365
- https://cloud.tencent.com/developer/article/2651910
- https://github.com/kk12-30/2025hvv
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
