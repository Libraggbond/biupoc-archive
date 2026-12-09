---
title: PHPSHE 注入漏洞
cve: ''
severity: 中危
type: 其他
vendor: php
product: PHP
published: '2025-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OFuE4m8pEA8c1-Mg6W0L2qYirowjhAEXyCGnCo6wqrA489aJaPuUypT4qRE
references:
- https://anquan.baidu.com/article/697
- https://www.cnblogs.com/Spec/p/10718046.html
- https://blog.csdn.net/weixin_51681694/article/details/130325545
- https://avd.aliyun.com/detail?id=AVD-02021-0672
- https://qkl.seebug.org/appdir/PHPSHE
- https://cloud.tencent.com/developer/article/1076022
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-82259
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-049504
- https://qkl.seebug.org/vuldb/ssvid-97123
- https://avd.aliyun.com/detail?id=AVD-2019-9762
- https://cn-sec.com/archives/76075.html
- https://cve.imfht.com/product/phpshe
- https://www.sentinelone.com/vulnerability-database/cve-2025-3553/
---

# PHPSHE 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OFuE4m8pEA8c1-Mg6W0L2qYirowjhAEXyCGnCo6wqrA489aJaPuUypT4qRE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：PHP
- **收录日期**：2025-04-17
- **PoC 状态**：Not yet public

## 描述

PHPSHE是中国灵宝简好网络科技（PHPSHE）公司的一套网上商城系统。该系统支持快递跟踪、在线聊天、订单评价和数据统计等功能。 PHPSHE 1.8版本存在注入漏洞，该漏洞源于文件/admin.php中参数brand_id操作不当，可能导致SQL注入攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://anquan.baidu.com/article/697
- https://www.cnblogs.com/Spec/p/10718046.html
- https://blog.csdn.net/weixin_51681694/article/details/130325545
- https://avd.aliyun.com/detail?id=AVD-02021-0672
- https://qkl.seebug.org/appdir/PHPSHE
- https://cloud.tencent.com/developer/article/1076022
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-82259
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2014-049504
- https://qkl.seebug.org/vuldb/ssvid-97123
- https://avd.aliyun.com/detail?id=AVD-2019-9762
- https://cn-sec.com/archives/76075.html
- https://cve.imfht.com/product/phpshe
- https://www.sentinelone.com/vulnerability-database/cve-2025-3553/
