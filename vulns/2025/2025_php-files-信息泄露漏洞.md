---
title: php-files / 信息泄露漏洞
cve: ''
severity: 中危
type: 信息泄露
vendor: ''
product: php-files
published: '2025-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dpbeyR_kuM1qTfmDguhR4SjzxU-uo2ahwY4HcT3FrYBM4aC8DNFlRS85SpPC3qPcH7kMSXbyjGEJ
references:
- https://github.com/thedarknessdied/Ruijie_EG_Easy_Gateway_PHPINFO.VIEW.PHP_Information_Disclosure_Vulnerability
- https://cloud.tencent.com/developer/news/23179
- https://www.cnblogs.com/white-persist/p/19892449
- https://edu.51cto.com/article/note/35611.html
- https://blog.csdn.net/weixin_43822401/article/details/140098965
- https://www.juhe.cn/news/index/id/9657
- https://wiki.wgpsec.org/knowledge/web/fileincludes.html
- https://www.h3c.com/cn/d_202302/1782213_30003_0.htm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/XAMPP-phpinfo.php-%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/232358
- https://juejin.cn/post/7097033862647283742
- https://medium.com/@bevennyamande/exposure-of-internal-php-source-code-leading-to-credential-sensitive-data-leakage-209383740e1e
- https://serverfault.com/questions/1075605/what-information-in-phpinfo-is-sensitive
- https://www.linkedin.com/pulse/exposed-infophp-files-security-risk-your-website-wei-che-hung-wvygf
---

# php-files / 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dpbeyR_kuM1qTfmDguhR4SjzxU-uo2ahwY4HcT3FrYBM4aC8DNFlRS85SpPC3qPcH7kMSXbyjGEJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：信息泄露
- **影响产品**：php-files
- **收录日期**：2025-06-20
- **PoC 状态**：Not yet public

## 描述

该漏洞是由于备份文件（如settings.php.bak、settings.php.old等）未被正确保护，导致敏感信息（如数据库名称、数据库连接信息等）可能被泄露。攻击者可以通过访问这些备份文件获取敏感信息，从而进一步攻击目标系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/thedarknessdied/Ruijie_EG_Easy_Gateway_PHPINFO.VIEW.PHP_Information_Disclosure_Vulnerability
- https://cloud.tencent.com/developer/news/23179
- https://www.cnblogs.com/white-persist/p/19892449
- https://edu.51cto.com/article/note/35611.html
- https://blog.csdn.net/weixin_43822401/article/details/140098965
- https://www.juhe.cn/news/index/id/9657
- https://wiki.wgpsec.org/knowledge/web/fileincludes.html
- https://www.h3c.com/cn/d_202302/1782213_30003_0.htm
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/XAMPP-phpinfo.php-%E4%BF%A1%E6%81%AF%E6%B3%84%E6%BC%8F%E6%BC%8F%E6%B4%9E.md
- https://www.anquanke.com/post/id/232358
- https://juejin.cn/post/7097033862647283742
- https://medium.com/@bevennyamande/exposure-of-internal-php-source-code-leading-to-credential-sensitive-data-leakage-209383740e1e
- https://serverfault.com/questions/1075605/what-information-in-phpinfo-is-sensitive
- https://www.linkedin.com/pulse/exposed-infophp-files-security-risk-your-website-wei-che-hung-wvygf
