---
title: 29网课交单平台 epay SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2024
vendor: ''
product: epay
published: '2024-08-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xP2UxJHAdOjtMI5qjD55UXpjWyhcs2UBi8Noy1E4oj1ijdxQ45Dn48YJz5B1nBfFq6caFiwHKKn0X1xZ0mqM6M3Y1TCf
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0/29%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0epay.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.wsisp.com/helps/20831.html
- https://blog.csdn.net/m0_62828084/article/details/145578393
- https://www.ddpoc.com/DVB-2024-7249.html
- https://cn-sec.com/archives/2854138.html
- https://cn-sec.com/archives/tag/29%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0
- https://cn-sec.com/archives/2835720.html
- https://blog.csdn.net/u010025272/category_8086319.html
- https://wiki.shikangsi.com/list/wiki/?page=60
---

# 29网课交单平台 epay SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xP2UxJHAdOjtMI5qjD55UXpjWyhcs2UBi8Noy1E4oj1ijdxQ45Dn48YJz5B1nBfFq6caFiwHKKn0X1xZ0mqM6M3Y1TCf) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2024
- **影响产品**：epay
- **收录日期**：2024-08-01
- **PoC 状态**：Not yet public

## 描述

29网课交单平台是一个在线学习平台，用于帮助学生完成网络课程的学习任务。这个平台提供了包括登录、注册、用户界面、任务进度列表等多种功能,用户可以通过平台管理自己的学习进度，查看和提交作业等。epay&nbsp;接口存在 SQL 注入漏洞，可导致数据库信息泄露从而获取敏感信息，甚至可能被攻击者进一步利用造成更大危害。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0/29%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0epay.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.wsisp.com/helps/20831.html
- https://blog.csdn.net/m0_62828084/article/details/145578393
- https://www.ddpoc.com/DVB-2024-7249.html
- https://cn-sec.com/archives/2854138.html
- https://cn-sec.com/archives/tag/29%E7%BD%91%E8%AF%BE%E4%BA%A4%E5%8D%95%E5%B9%B3%E5%8F%B0
- https://cn-sec.com/archives/2835720.html
- https://blog.csdn.net/u010025272/category_8086319.html
- https://wiki.shikangsi.com/list/wiki/?page=60
