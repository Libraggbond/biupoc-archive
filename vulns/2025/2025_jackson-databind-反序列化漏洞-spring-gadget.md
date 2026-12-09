---
title: jackson-databind 反序列化漏洞（spring gadget）
cve: ''
severity: 高危
type: 反序列化漏洞
vendor: spring
product: jackson-databind
published: '2025-01-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wN01R08bUdkoe2WEqkPDmV53e3iVOcA6o-ZG-RfsMtyIMS1GEVeunhi4QfmTcRqXa1ekIkDngZG5yfLgjC2c1MPsBlAIf46yIIY8Z2jdQZ_t
references:
- https://www.secevery.com/toBugInfo?id=1876522881582415874
- https://github.com/Threekiii/Awesome-POC/blob/master/%E5%BC%80%E5%8F%91%E6%A1%86%E6%9E%B6%E6%BC%8F%E6%B4%9E/Jackson-databind%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%20CVE-2017-7525%2BCVE-2017-17485.md
- https://www.anquanke.com/post/id/227943
- https://www.cnblogs.com/LittleHann/p/17811918.html
- https://zhuanlan.zhihu.com/p/1923706452289225199
- https://blog.csdn.net/caiqiiqi/article/details/105193411
- https://spring.io/security/cve-2017-4995
- https://github.com/shadowsock5/jackson-databind-POC/blob/master/README.md
- https://cloud.tencent.com/developer/article/2098636
- https://www.aliyun.com/notice/116494
- https://drun1baby.top/2023/12/07/Jackson-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%EF%BC%88%E4%B8%80%EF%BC%89%E6%BC%8F%E6%B4%9E%E5%8E%9F%E7%90%86/
- https://www.geekby.site/2019/07/jackson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.h3c.com/cn/d_202112/1519639_30003_0.htm
- https://community.f5.com/kb/technicalarticles/jackson-databind---a-story-of-blacklisting-java-deserialization-gadgets/283405
- https://github.com/lorenzodegiorgi/jackson-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2020-11619/
- https://nvd.nist.gov/vuln/detail/CVE-2020-5411
- https://cowtowncoder.medium.com/on-jackson-cves-dont-panic-here-is-what-you-need-to-know-54cd0d6e8062
- https://spring.io/security/cve-2020-5411
---

# jackson-databind 反序列化漏洞（spring gadget）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wN01R08bUdkoe2WEqkPDmV53e3iVOcA6o-ZG-RfsMtyIMS1GEVeunhi4QfmTcRqXa1ekIkDngZG5yfLgjC2c1MPsBlAIf46yIIY8Z2jdQZ_t) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：反序列化漏洞
- **影响产品**：jackson-databind
- **收录日期**：2025-01-07
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1876522881582415874
- https://github.com/Threekiii/Awesome-POC/blob/master/%E5%BC%80%E5%8F%91%E6%A1%86%E6%9E%B6%E6%BC%8F%E6%B4%9E/Jackson-databind%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%20CVE-2017-7525%2BCVE-2017-17485.md
- https://www.anquanke.com/post/id/227943
- https://www.cnblogs.com/LittleHann/p/17811918.html
- https://zhuanlan.zhihu.com/p/1923706452289225199
- https://blog.csdn.net/caiqiiqi/article/details/105193411
- https://spring.io/security/cve-2017-4995
- https://github.com/shadowsock5/jackson-databind-POC/blob/master/README.md
- https://cloud.tencent.com/developer/article/2098636
- https://www.aliyun.com/notice/116494
- https://drun1baby.top/2023/12/07/Jackson-%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%EF%BC%88%E4%B8%80%EF%BC%89%E6%BC%8F%E6%B4%9E%E5%8E%9F%E7%90%86/
- https://www.geekby.site/2019/07/jackson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://www.h3c.com/cn/d_202112/1519639_30003_0.htm
- https://community.f5.com/kb/technicalarticles/jackson-databind---a-story-of-blacklisting-java-deserialization-gadgets/283405
- https://github.com/lorenzodegiorgi/jackson-vulnerability
- https://www.sentinelone.com/vulnerability-database/cve-2020-11619/
- https://nvd.nist.gov/vuln/detail/CVE-2020-5411
- https://cowtowncoder.medium.com/on-jackson-cves-dont-panic-here-is-what-you-need-to-know-54cd0d6e8062
- https://spring.io/security/cve-2020-5411
