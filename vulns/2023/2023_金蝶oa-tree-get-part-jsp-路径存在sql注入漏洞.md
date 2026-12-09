---
title: 金蝶OA /tree/get_part.jsp 路径存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金蝶
product: 金蝶OA
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T4L1hrw0_4TLsmvOX5UIabtOpRrt2Jd0N4ppbCsQmLpfXJmJ5zjYGjEToqR48ISVQ_Hf9xEgrhma4YTVhKl0xKmBJtAG810KfEB-Rxq5TIwTYQ
references:
- https://qkl.seebug.org/vuldb/ssvid-92234
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0129822
- https://qkl.seebug.org/vuldb/ssvid-93833
- https://qkl.seebug.org/appdir/Kingdee
- https://qkl.seebug.org/vuldb/ssvid-93762
---

# 金蝶OA /tree/get_part.jsp 路径存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T4L1hrw0_4TLsmvOX5UIabtOpRrt2Jd0N4ppbCsQmLpfXJmJ5zjYGjEToqR48ISVQ_Hf9xEgrhma4YTVhKl0xKmBJtAG810KfEB-Rxq5TIwTYQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金蝶OA
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

Kingdee-OA系统/kingdee/tree/tree/get_part.jsp文件ids参数sql注入，可造成数据泄露，甚至服务器被入侵

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-92234
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2015-0129822
- https://qkl.seebug.org/vuldb/ssvid-93833
- https://qkl.seebug.org/appdir/Kingdee
- https://qkl.seebug.org/vuldb/ssvid-93762
