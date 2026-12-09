---
title: Smartadmin 简致微信管理系统默认口令漏洞
cve: ''
severity: 中危
type: 两高一弱2025,默认口令
vendor: ''
product: Smartadmin简致微信管理系统
published: '2026-01-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/by1Z8HqbdDVAaTrJvjU9anqUpt-KMqPSOt3adrqfpQsUCBs6Ahn-yzWCXp7YyGHSqQ3asV3sPUvyMtOkf8FFwuc2rJNl_8SxDlqy4P9SW7o
references:
- https://www.suibianlu.com/21607.html
- https://github.com/Awrrays/Frame-DefaultPass
- https://cn-sec.com/archives/2235990.html
- https://cn-sec.com/archives/2236746.html
- https://www.cnblogs.com/kalixcn/p/17859536.html
- https://www.sppc.edu.cn/_upload/article/files/7f/b7/ca5bd645413ea76b39b296414569/21d9f139-f611-4a29-96fe-ffee79c35669.docx
- https://buaq.net/go-200318.html
---

# Smartadmin 简致微信管理系统默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/by1Z8HqbdDVAaTrJvjU9anqUpt-KMqPSOt3adrqfpQsUCBs6Ahn-yzWCXp7YyGHSqQ3asV3sPUvyMtOkf8FFwuc2rJNl_8SxDlqy4P9SW7o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：两高一弱2025,默认口令
- **影响产品**：Smartadmin简致微信管理系统
- **收录日期**：2026-01-05
- **PoC 状态**：Not yet public

## 描述

目前尚未有公开的明确关于Smartadmin简致微信管理系统弱口令漏洞的详细报道和具体技术细节。从Smartadmin官方介绍来看，该系统强调其安全体系满足国家《网络安全-三级等保》《数据安全》功能要求，例如设置了连续登录失败5次锁定账户30分钟、密码复杂度至少三种字符且最小8位等安全策略，这在一定程度上可以防范弱口令漏洞的出现。但如果用户在使用过程中未遵循相关安全建议，比如未按照要求设置强密码，仍可能存在弱口令风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.suibianlu.com/21607.html
- https://github.com/Awrrays/Frame-DefaultPass
- https://cn-sec.com/archives/2235990.html
- https://cn-sec.com/archives/2236746.html
- https://www.cnblogs.com/kalixcn/p/17859536.html
- https://www.sppc.edu.cn/_upload/article/files/7f/b7/ca5bd645413ea76b39b296414569/21d9f139-f611-4a29-96fe-ffee79c35669.docx
- https://buaq.net/go-200318.html
