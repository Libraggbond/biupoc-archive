---
title: 信呼OA 前台index.php存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 信呼OA
published: '2025-04-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mZWrpGxxBx5hfjnYFVzAxf1NMD1URTlLsAPaSppGIVEYToYgBWY8vjXamJns7WUPaB2f9thGLyHgYsN_d9FCMEXC3eN_0FW6
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E5%8A%9E%E5%85%AC%E7%B3%BB%E7%BB%9F%E5%89%8D%E5%8F%B0index.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1909184238278459393
- https://blog.csdn.net/jd_cx/article/details/148151547
- https://github.com/zan8in/wy876-POC/blob/main/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E7%B3%BB%E7%BB%9Findex%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://wiki.shikangsi.com/post/share/789dad54-851b-4ec6-a1f6-11271e30db71
- https://cn-sec.com/archives/3037897.html
- https://blog.csdn.net/Libao657/article/details/143175175
- https://www.ddpoc.com/DVB-2024-7795.html
---

# 信呼OA 前台index.php存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mZWrpGxxBx5hfjnYFVzAxf1NMD1URTlLsAPaSppGIVEYToYgBWY8vjXamJns7WUPaB2f9thGLyHgYsN_d9FCMEXC3eN_0FW6) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：信呼OA
- **收录日期**：2025-04-07
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E5%8A%9E%E5%85%AC%E7%B3%BB%E7%BB%9F%E5%89%8D%E5%8F%B0index.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1909184238278459393
- https://blog.csdn.net/jd_cx/article/details/148151547
- https://github.com/zan8in/wy876-POC/blob/main/%E4%BF%A1%E5%91%BCOA/%E4%BF%A1%E5%91%BCOA%E7%B3%BB%E7%BB%9Findex%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://wiki.shikangsi.com/post/share/789dad54-851b-4ec6-a1f6-11271e30db71
- https://cn-sec.com/archives/3037897.html
- https://blog.csdn.net/Libao657/article/details/143175175
- https://www.ddpoc.com/DVB-2024-7795.html
