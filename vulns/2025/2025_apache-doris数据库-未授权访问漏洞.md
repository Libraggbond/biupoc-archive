---
title: Apache Doris数据库 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: apache
product: Apache Doris
published: '2025-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wtbmF7NsKxLkw8z8HA7ndyhy4WHoymwiZoMPuc-__MJ_dOTTs_B720_FldHqnPBds7Hlxl5b17sekasvJYUVxL6kvWHjyA
references:
- https://www.sxxdckj.com/cms/a/Apache-Doris-shou-quan-wen-ti-lou-dong.html
- https://github.com/apache/doris/discussions/11540
- https://blog.csdn.net/beihai_kun/article/details/154803044
- https://doris-forum.org.cn/questions/D1ax/yi-ji-lu-wei-shou-quan-fang-wen-lou-dong
- https://github.com/apache/incubator-doris/issues/2997
- https://cn-sec.com/archives/2610397.html
- https://docs.escape.tech/documentation/reference/vulnerabilities/doris_default_login/
---

# Apache Doris数据库 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wtbmF7NsKxLkw8z8HA7ndyhy4WHoymwiZoMPuc-__MJ_dOTTs_B720_FldHqnPBds7Hlxl5b17sekasvJYUVxL6kvWHjyA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Apache Doris
- **收录日期**：2025-01-23
- **PoC 状态**：Not yet public

## 描述

攻击者无需认证访问只需要输入用户名root既可到内部数据，可能导致敏感信息泄露，黑客也可以恶意执行命令来清空所有数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sxxdckj.com/cms/a/Apache-Doris-shou-quan-wen-ti-lou-dong.html
- https://github.com/apache/doris/discussions/11540
- https://blog.csdn.net/beihai_kun/article/details/154803044
- https://doris-forum.org.cn/questions/D1ax/yi-ji-lu-wei-shou-quan-fang-wen-lou-dong
- https://github.com/apache/incubator-doris/issues/2997
- https://cn-sec.com/archives/2610397.html
- https://docs.escape.tech/documentation/reference/vulnerabilities/doris_default_login/
