---
title: 用友-U8-Cloud approveservlet SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-11-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wh0sQ9rYsWBz6YaMTEWx0eNr_B3ViQpeHAhGRqTXP8KVZ_ZAnUKQyQp_Wced1ZELc1mYFzPvMmvCF4srpFvEcBJcNGEtU20
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/7219
- https://ddpoc.com/DVB-2024-8076.html
- https://cn-sec.com/archives/3400258.html
- https://cn-sec.com/archives/3386207.html
- https://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-U8-Cloud-cun-zai-SQL-zhu-ru-lou-dong.html
- https://www.yingjikeji.cn/sys-nd/634.html
- https://www.h3c.com/cn/d_202408/2257879_30003_0.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-03905
---

# 用友-U8-Cloud approveservlet SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wh0sQ9rYsWBz6YaMTEWx0eNr_B3ViQpeHAhGRqTXP8KVZ_ZAnUKQyQp_Wced1ZELc1mYFzPvMmvCF4srpFvEcBJcNGEtU20) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-11-01
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/7219
- https://ddpoc.com/DVB-2024-8076.html
- https://cn-sec.com/archives/3400258.html
- https://cn-sec.com/archives/3386207.html
- https://www.sxxdckj.com/cms/a/yong-you-wang-luo-ke-ji-gu-fen-you-xian-gong-si-U8-Cloud-cun-zai-SQL-zhu-ru-lou-dong.html
- https://www.yingjikeji.cn/sys-nd/634.html
- https://www.h3c.com/cn/d_202408/2257879_30003_0.htm
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-03905
