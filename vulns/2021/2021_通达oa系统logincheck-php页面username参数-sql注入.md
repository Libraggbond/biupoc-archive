---
title: 通达OA系统logincheck.php页面USERNAME参数-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: 通达
product: 通达OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SzDYPdZQJ9nxW3pMo9TbZDzF9iob2Gx-urWUzOF8UcdbM0W9NFnX34iDB0jvpdzhmk5kAE_h4bS4Vd3pfLK9KxxLn47HGvCVhqhTKQ8utTjg2TcVRg
references:
- https://www.ddpoc.com/DVB-2021-1553.html
---

# 通达OA系统logincheck.php页面USERNAME参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SzDYPdZQJ9nxW3pMo9TbZDzF9iob2Gx-urWUzOF8UcdbM0W9NFnX34iDB0jvpdzhmk5kAE_h4bS4Vd3pfLK9KxxLn47HGvCVhqhTKQ8utTjg2TcVRg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：通达OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】通达OA系统 【漏洞描述】通达OA系统的/logincheck.php文件USERNAME参数存在sql注入，可造成信息数据泄露，攻击者可利用该漏洞执行SQL指令，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1553.html
