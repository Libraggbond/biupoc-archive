---
title: 蓝凌OA /ekp/data/sys-common/dataxml.tmpl 命令执行漏洞
cve: ''
severity: 严重
type: AI,HW-2025,命令执行
vendor: 蓝凌
product: 蓝凌OA
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ldImdweIJwARnVPutb55mXR505d7fIUPZOOuM3KSE23LFfL2mdglOpqs8oeP3XNdKoi703cTj2f9Mo0cpxJ0bSGB5oJ3lMff9AKZP3Okzoc2kAXy
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9Fdataxml.tmpl%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-7834.html
- https://cn-sec.com/archives/2273341.html
- https://blog.csdn.net/LongL_GuYu/article/details/140599529
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8COA%20treexml.tmpl%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/lan-ling-oalou-dong-li-yong-zong-jie
- https://jiushill.github.io/posts/980cff8b.html
- https://blog.csdn.net/LiangYueSec/article/details/140541548
- https://www.hackjie.com/docs/3285.html
---

# 蓝凌OA /ekp/data/sys-common/dataxml.tmpl 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ldImdweIJwARnVPutb55mXR505d7fIUPZOOuM3KSE23LFfL2mdglOpqs8oeP3XNdKoi703cTj2f9Mo0cpxJ0bSGB5oJ3lMff9AKZP3Okzoc2kAXy) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：AI,HW-2025,命令执行
- **影响产品**：蓝凌OA
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

蓝凌OA系统存在命令执行漏洞，攻击者可以通过向/ekp/data/sys-common/dataxml.tmpl接口发送特制的请求，利用该漏洞执行任意系统命令，可能导致服务器被完全控制，敏感数据泄露或系统服务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8CEKP%E7%B3%BB%E7%BB%9Fdataxml.tmpl%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-7834.html
- https://cn-sec.com/archives/2273341.html
- https://blog.csdn.net/LongL_GuYu/article/details/140599529
- https://github.com/adysec/POC/blob/main/wpoc/%E8%93%9D%E5%87%8COA/%E8%93%9D%E5%87%8COA%20treexml.tmpl%20%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://www.lmboke.com/archives/lan-ling-oalou-dong-li-yong-zong-jie
- https://jiushill.github.io/posts/980cff8b.html
- https://blog.csdn.net/LiangYueSec/article/details/140541548
- https://www.hackjie.com/docs/3285.html
