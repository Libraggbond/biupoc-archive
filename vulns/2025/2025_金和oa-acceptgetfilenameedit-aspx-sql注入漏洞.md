---
title: 金和OA AcceptGetFileNameEdit.aspx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2025-09-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rdURZL7U_IvLHvwwJpFfX86rxYAq65H90VU5sMhX2EUrPFKr759l69AoSR4Wne8ZyNxkvRMA3tYW0z7vuuswbAZU7_L59-uhhwVQLw
references:
- https://mrxn.net/jswz/jhsoft-AcceptGetFileNameEdit-sqli-2.html
- https://ddpoc.com/DVB-2025-10167.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6-GeneralXmlhttpPage.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_69010236/article/details/135852223
- https://starmap.dbappsecurity.com.cn/info/6975
- https://www.cnblogs.com/0neOr2eR0/p/18733376
- http://www.yxfzedu.com/article/3343
---

# 金和OA AcceptGetFileNameEdit.aspx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rdURZL7U_IvLHvwwJpFfX86rxYAq65H90VU5sMhX2EUrPFKr759l69AoSR4Wne8ZyNxkvRMA3tYW0z7vuuswbAZU7_L59-uhhwVQLw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-09-06
- **PoC 状态**：Not yet public

## 描述

金和OA AcceptGetFileNameEdit.aspx 存在SQL注入漏洞，攻击者可构造恶意请求获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-AcceptGetFileNameEdit-sqli-2.html
- https://ddpoc.com/DVB-2025-10167.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6-GeneralXmlhttpPage.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_69010236/article/details/135852223
- https://starmap.dbappsecurity.com.cn/info/6975
- https://www.cnblogs.com/0neOr2eR0/p/18733376
- http://www.yxfzedu.com/article/3343
