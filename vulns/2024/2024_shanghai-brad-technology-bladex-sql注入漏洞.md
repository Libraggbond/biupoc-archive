---
title: Shanghai Brad Technology BladeX SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: ''
product: Brad Technology BladeX
published: '2024-03-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I2UBRvMETGNvdHH23asxu5pQ0rR8-5oE2Ks0Vf_2h91piKKri-2-GiZG3g78nO7ZcZizSBHuhnxZaw6HXVPRUD-OB1M0nmhu
references:
- https://avd.aliyun.com/detail?id=AVD-2024-3039
- https://vuldb.com/vuln/258426
- https://sns.bladex.cn/q-12294.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-38075
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/SpringBlade/SpringBlade%E7%B3%BB%E7%BB%9Fusual%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_44337800/article/details/141229531
- https://www.sxxdckj.com/cms/a/shang-hai-bu-lei-de-ke-ji-you-xian-gong-si-Saber-qi-ye-ji-kai-fa-ping-tai-cun-zai-SQL-zhu-ru-lou-dong.html
- https://sns.bladex.cn/q-11306.html
- https://www.sentinelone.com/vulnerability-database/cve-2024-3039/
- https://nvd.nist.gov/vuln/detail/CVE-2024-3039
- https://access.redhat.com/security/cve/cve-2024-3039
- https://www.cve.org/CVERecord?id=CVE-2024-3039
---

# Shanghai Brad Technology BladeX SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I2UBRvMETGNvdHH23asxu5pQ0rR8-5oE2Ks0Vf_2h91piKKri-2-GiZG3g78nO7ZcZizSBHuhnxZaw6HXVPRUD-OB1M0nmhu) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：Brad Technology BladeX
- **收录日期**：2024-03-29
- **PoC 状态**：Not yet public

## 描述

Shanghai Brad Technology BladeX是中国上海布雷德科技（Shanghai Brad Technology）公司的一个 SpringBoot 快速开发平台。 Shanghai Brad Technology BladeX 3.4.0版本存在SQL注入漏洞，该漏洞源于文件/api/blade-user/export-user存在SQL注入漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-3039
- https://vuldb.com/vuln/258426
- https://sns.bladex.cn/q-12294.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-38075
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/SpringBlade/SpringBlade%E7%B3%BB%E7%BB%9Fusual%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_44337800/article/details/141229531
- https://www.sxxdckj.com/cms/a/shang-hai-bu-lei-de-ke-ji-you-xian-gong-si-Saber-qi-ye-ji-kai-fa-ping-tai-cun-zai-SQL-zhu-ru-lou-dong.html
- https://sns.bladex.cn/q-11306.html
- https://www.sentinelone.com/vulnerability-database/cve-2024-3039/
- https://nvd.nist.gov/vuln/detail/CVE-2024-3039
- https://access.redhat.com/security/cve/cve-2024-3039
- https://www.cve.org/CVERecord?id=CVE-2024-3039
