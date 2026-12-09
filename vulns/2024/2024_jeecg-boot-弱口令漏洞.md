---
title: Jeecg-Boot 弱口令漏洞
cve: ''
severity: 严重
type: 弱口令
vendor: jeecg
product: Jeecg
published: '2024-02-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_FX_ympK6lCwQtcsmNapokUrn8dR1Djlj1UF99xGMTUJQ-YZ6nKx90A7QFxhmf86epe5
references:
- https://blog.csdn.net/kelenwait/article/details/118358595
- https://zone.huoxian.cn/d/2990
- https://blog.csdn.net/aa123/article/details/154590216
- https://github.com/jeecgboot/JeecgBoot/issues/9196
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://www.moonsec.com/9096.html
- https://www.wangsu.com/news/content/blog/3742
- https://nic.xaut.edu.cn/info/11846/332381.htm
- https://stack.chaitin.com/vuldb/detail/037e1717-c263-4af6-9fb6-7a57be5d9dd0
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%AE%89%E5%85%A8%E8%89%BA%E6%9C%AF%5D-2023-7-25-jeecg-boot%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%E8%AE%B0%E5%BD%95.md
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
- https://github.com/Threekiii/Awesome-POC
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/Apibug/SecPost
- https://app.opencve.io/cve/?vendor=jeecg
- https://nvd.nist.gov/vuln/detail/CVE-2023-24789
- https://www.sentinelone.com/vulnerability-database/cve-2026-9581/
- https://pentest-tools.com/vulnerabilities-exploits/jeecgboot-v371-sql-injection_25886
- https://github.com/jeecgboot/JeecgBoot/issues/9491
---

# Jeecg-Boot 弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_FX_ympK6lCwQtcsmNapokUrn8dR1Djlj1UF99xGMTUJQ-YZ6nKx90A7QFxhmf86epe5) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：弱口令
- **影响产品**：Jeecg
- **收录日期**：2024-02-26
- **PoC 状态**：Not yet public

## 描述

Jeecg-Boot是一款基于代码生成器的Java快速开发平台，它以Spring Boot为核心框架。若管理员使用默认的或者过简单的密码，那么就可能存在弱口令漏洞。这可能允许未经授权的用户或者攻击者访问和控制整个系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/kelenwait/article/details/118358595
- https://zone.huoxian.cn/d/2990
- https://blog.csdn.net/aa123/article/details/154590216
- https://github.com/jeecgboot/JeecgBoot/issues/9196
- https://zhuanlan.zhihu.com/p/1888282077968958078
- https://www.moonsec.com/9096.html
- https://www.wangsu.com/news/content/blog/3742
- https://nic.xaut.edu.cn/info/11846/332381.htm
- https://stack.chaitin.com/vuldb/detail/037e1717-c263-4af6-9fb6-7a57be5d9dd0
- https://github.com/izj007/wechat/blob/main/articles/%5B%E5%AE%89%E5%85%A8%E8%89%BA%E6%9C%AF%5D-2023-7-25-jeecg-boot%E7%9A%84%E4%B8%80%E4%BA%9B%E6%BC%8F%E6%B4%9E%E8%AE%B0%E5%BD%95.md
- https://github.com/qingchenhh/qc_poc/blob/main/%E4%B8%80%E4%BA%9B%E4%B9%B1%E4%B8%83%E5%85%AB%E7%B3%9F%E7%9A%84POC.md
- https://github.com/Threekiii/Awesome-POC
- https://github.com/eeeeeeeeee-code/POC
- https://github.com/Apibug/SecPost
- https://app.opencve.io/cve/?vendor=jeecg
- https://nvd.nist.gov/vuln/detail/CVE-2023-24789
- https://www.sentinelone.com/vulnerability-database/cve-2026-9581/
- https://pentest-tools.com/vulnerabilities-exploits/jeecgboot-v371-sql-injection_25886
- https://github.com/jeecgboot/JeecgBoot/issues/9491
