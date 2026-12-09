---
title: 致远互联FE协作办公平台 loadInforData.jsp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 致远
product: 致远互联FE协作办公平台
published: '2025-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZdVyucYreAjinLt0gOzCvbB_RkFak2dg9dhrrRTsu2wcK0A5ITd5xYkvkTxzyTk6Ee6M6OPrSKBV6-KP6Jp76_hOR78YN_wGCIG_rd1U77SZNWauDyuk3J6g7CV8
references:
- https://qkl.seebug.org/vuldb/ssvid-91564
- https://blog.csdn.net/2303_77176437/article/details/145344814
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2014-073079
- https://cn-sec.com/archives/24170.html
- https://blog.csdn.net/2303_77176437/category_12825452.html
---

# 致远互联FE协作办公平台 loadInforData.jsp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZdVyucYreAjinLt0gOzCvbB_RkFak2dg9dhrrRTsu2wcK0A5ITd5xYkvkTxzyTk6Ee6M6OPrSKBV6-KP6Jp76_hOR78YN_wGCIG_rd1U77SZNWauDyuk3J6g7CV8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：致远互联FE协作办公平台
- **收录日期**：2025-02-12
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-91564
- https://blog.csdn.net/2303_77176437/article/details/145344814
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://wooyun.laolisafe.com/bug_detail.php?wybug_id=wooyun-2014-073079
- https://cn-sec.com/archives/24170.html
- https://blog.csdn.net/2303_77176437/category_12825452.html
