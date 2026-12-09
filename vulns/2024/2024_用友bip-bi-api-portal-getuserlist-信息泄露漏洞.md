---
title: 用友BIP /bi/api/Portal/GetUserList 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: 用友
product: 用友BIP
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dbhEltzBXKCwRDLvcs1lA8xC2zmYLfsCDp_VU0tV3ZBUo8YG2qjKJmFkRP-mObGCaER0dW0ws1UGntnQu98K7NXngvmkHji_LaX7panhv_bt8w
references:
- https://www.cnblogs.com/0day-li/p/19007070
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/4796916.html
- https://www.gm7.org/archives/41188
- https://zone.ci/aliyun/ali_nonvd/243208.html
- https://github.com/qi4L/yongyouScan-go
- https://www.cnvd.org.cn/patchInfo/show/805891
---

# 用友BIP /bi/api/Portal/GetUserList 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dbhEltzBXKCwRDLvcs1lA8xC2zmYLfsCDp_VU0tV3ZBUo8YG2qjKJmFkRP-mObGCaER0dW0ws1UGntnQu98K7NXngvmkHji_LaX7panhv_bt8w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：用友BIP
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

用友BIP是以数智平台+十大领域的场景服务+大规模生态为基本产品形态的融合服务群。用友BIP/bi/api/Portal/GetUserList接口存在信息泄露，攻击者可利用该漏洞获取管理员的账号密码相关信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/0day-li/p/19007070
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/4796916.html
- https://www.gm7.org/archives/41188
- https://zone.ci/aliyun/ali_nonvd/243208.html
- https://github.com/qi4L/yongyouScan-go
- https://www.cnvd.org.cn/patchInfo/show/805891
