---
title: 狮子鱼CMS /index.php?s=/Utility/file SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 狮子鱼CMS
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RAA4i35qrH-DnLx8IOOHHnRcR1EE9ASqKRQDhs1rndOjMuNF8x3m-k6SMjEypHU5rmwOlXDoRylG2UmnFAd0LGyTr5dsuxaFTCrGrKF-8m9NBqI
references:
- https://www.ddpoc.com/DVB-2025-8984.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-ApiController.class.php-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-ApigoodController.class.php-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://xiaolong22333.top/archives/158/
- https://avd.aliyun.com/detail?id=AVD-2021-4328
- https://qkl.seebug.org/vuldb/ssvid-99356
- https://blog.csdn.net/weixin_42633229/article/details/117070546
- https://www.saury.net/comprehensive/docs/cms-poc
- https://github.com/wgpsec/peiqi-wiki/blob/master/PeiQi_Wiki/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS/README.md
---

# 狮子鱼CMS /index.php?s=/Utility/file SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RAA4i35qrH-DnLx8IOOHHnRcR1EE9ASqKRQDhs1rndOjMuNF8x3m-k6SMjEypHU5rmwOlXDoRylG2UmnFAd0LGyTr5dsuxaFTCrGrKF-8m9NBqI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：狮子鱼CMS
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

狮子鱼CMS（Lionfish CMS）某版本中存在文件（file）相关的SQL注入漏洞，攻击者可通过构造恶意请求利用该漏洞，非法操作数据库，可能导致数据泄露、篡改或服务器被进一步入侵。该漏洞属于Web应用程序安全风险，建议用户及时更新至官方修复版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8984.html
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-ApiController.class.php-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/cms/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS-ApigoodController.class.php-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://xiaolong22333.top/archives/158/
- https://avd.aliyun.com/detail?id=AVD-2021-4328
- https://qkl.seebug.org/vuldb/ssvid-99356
- https://blog.csdn.net/weixin_42633229/article/details/117070546
- https://www.saury.net/comprehensive/docs/cms-poc
- https://github.com/wgpsec/peiqi-wiki/blob/master/PeiQi_Wiki/CMS%E6%BC%8F%E6%B4%9E/%E7%8B%AE%E5%AD%90%E9%B1%BCCMS/README.md
