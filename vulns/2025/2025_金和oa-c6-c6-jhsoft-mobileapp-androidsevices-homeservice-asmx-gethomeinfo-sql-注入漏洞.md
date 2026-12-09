---
title: 金和OA C6 /c6/jhsoft.mobileapp/AndroidSevices/HomeService.asmx/GetHomeInfo SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱2025,盲注
vendor: 金和
product: 金和OA
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ng_WfsWkFm2bKR2AxMo_epf4Yi7ziS8QjcrfRUgPuVjQ1MRv7EWU56nKqs0oYIrQEs_UXsL8qi1K8Uf5_U8_Mc_d0cKcdt53nt6rks8EGPkT-SQA8aCThFSB25K3Uslvpgi2GltyeH8LGQGOq9NX1are
references:
- https://www.mhtsec.com/353/
- https://blog.csdn.net/weixin_69010236/article/details/135852223
- https://cn-sec.com/archives/2429108.html
- https://wx.zsxq.com/group/15288818145542/topic/411252454554848
- https://blog.csdn.net/qq_44905116/article/details/135552430
- https://cn-sec.com/archives/3730024.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E9%87%91%E5%92%8COA_HomeService.asmxSQL%E6%B3%A8%E5%85%A5.md
---

# 金和OA C6 /c6/jhsoft.mobileapp/AndroidSevices/HomeService.asmx/GetHomeInfo SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ng_WfsWkFm2bKR2AxMo_epf4Yi7ziS8QjcrfRUgPuVjQ1MRv7EWU56nKqs0oYIrQEs_UXsL8qi1K8Uf5_U8_Mc_d0cKcdt53nt6rks8EGPkT-SQA8aCThFSB25K3Uslvpgi2GltyeH8LGQGOq9NX1are) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：金和OA
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

金和OA C6是一款由金和软件公司开发的协同办公管理平台，旨在提升企业的办公效率和管理水平。该平台的 /c6/jhsoft.mobileapp/AndroidSevices/HomeService.asmx/GetHomeInfo 接口存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，未经授权地访问或修改数据库中的敏感数据，可能导致数据泄露或篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.mhtsec.com/353/
- https://blog.csdn.net/weixin_69010236/article/details/135852223
- https://cn-sec.com/archives/2429108.html
- https://wx.zsxq.com/group/15288818145542/topic/411252454554848
- https://blog.csdn.net/qq_44905116/article/details/135552430
- https://cn-sec.com/archives/3730024.html
- https://github.com/ibaiw/2024Hvv/blob/main/%E9%87%91%E5%92%8COA_HomeService.asmxSQL%E6%B3%A8%E5%85%A5.md
