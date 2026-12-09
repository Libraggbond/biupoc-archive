---
title: 万户OA govdocumentmanager_judge_receivenum.jsp 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户OA
published: '2025-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tMgK_-GA26DFrbMFKoK6laG7kOWpsmhXfZKkxxhgPkGJcq8q8cHVXNC-kiGhLRrt8Sfb349S5HD_MsJuK2D21bvzMFGPFmAovU2ShLYqV7f6DQyU7MbPGnNWBcuwYIXkuQ
references:
- https://mrxn.net/jswz/defaultroot-ezOFFICE-govdocumentmanager_judge_receivenum-numId-sqli.html
- https://cn-sec.com/archives/4096975.html
- https://www.ddpoc.com/DVB-2025-9236.html
- https://www.wlaqsys.com/archives/12197
- https://vulners.com/seebug/SSV:91581
- https://mrxn.net/record/202505
- https://cn-sec.com/archives/tag/judge
---

# 万户OA govdocumentmanager_judge_receivenum.jsp 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tMgK_-GA26DFrbMFKoK6laG7kOWpsmhXfZKkxxhgPkGJcq8q8cHVXNC-kiGhLRrt8Sfb349S5HD_MsJuK2D21bvzMFGPFmAovU2ShLYqV7f6DQyU7MbPGnNWBcuwYIXkuQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户OA
- **收录日期**：2025-02-10
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/defaultroot-ezOFFICE-govdocumentmanager_judge_receivenum-numId-sqli.html
- https://cn-sec.com/archives/4096975.html
- https://www.ddpoc.com/DVB-2025-9236.html
- https://www.wlaqsys.com/archives/12197
- https://vulners.com/seebug/SSV:91581
- https://mrxn.net/record/202505
- https://cn-sec.com/archives/tag/judge
