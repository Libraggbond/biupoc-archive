---
title: RMI-JMX 存在弱口令漏洞
cve: ''
severity: 高危
type: 弱口令
vendor: ''
product: RMI-JMX
published: '2026-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yszHFjDyQGqn6lQ89iI2Ox_s4yDW62o7_1WG6kv2wVpr9waALrzC1oPCqr5g3BYejVLYRN0pWXY
references:
- https://comate.baidu.com/zh/page/6u32irbq5tm
- https://www.cnblogs.com/0x28/p/15685164.html
- https://nosec.org/m/share/2544.html
- https://github.com/rambleZzz/jmxbfGUI
- https://www.anquanke.com/post/id/85442
- https://m0d9.me/2020/06/01/JMX%E7%B3%BB%E5%88%97%EF%BC%9A%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%EF%BC%88%E4%B8%89%EF%BC%89/
- https://developer.aliyun.com/article/1289175
- https://agent.csdn.net/683fb7e4606a8318e85af27b.html
- https://qinguan.github.io/2018/08/13/rmi-deserialization-vulnerability/
- https://blog.0kami.cn/blog/2020/java-jmx-rmi-20200310/
- https://cloud.tencent.com/developer/article/2472080
- https://rivers.chaitin.cn/blog/cq94eap0lnechd243590
- https://www.cnblogs.com/hetianlab/p/18310050
- https://su18.org/post/rmi-attack/
- https://blog.csdn.net/xxsiyao/article/details/118732687
- https://stackoverflow.com/questions/60537915/how-to-fix-java-jmx-rmi-accessible-without-credentials
- https://www.acunetix.com/vulnerabilities/web/java-management-extensions-jmx-rmi-service-detected/
- https://mogwailabs.de/en/blog/2019/04/attacking-rmi-based-jmx-services/
---

# RMI-JMX 存在弱口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yszHFjDyQGqn6lQ89iI2Ox_s4yDW62o7_1WG6kv2wVpr9waALrzC1oPCqr5g3BYejVLYRN0pWXY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：弱口令
- **影响产品**：RMI-JMX
- **收录日期**：2026-02-09
- **PoC 状态**：Not yet public

## 描述

RMI-JMX 存在弱口令漏洞，攻击者可以利用该漏洞获取系统敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://comate.baidu.com/zh/page/6u32irbq5tm
- https://www.cnblogs.com/0x28/p/15685164.html
- https://nosec.org/m/share/2544.html
- https://github.com/rambleZzz/jmxbfGUI
- https://www.anquanke.com/post/id/85442
- https://m0d9.me/2020/06/01/JMX%E7%B3%BB%E5%88%97%EF%BC%9A%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%EF%BC%88%E4%B8%89%EF%BC%89/
- https://developer.aliyun.com/article/1289175
- https://agent.csdn.net/683fb7e4606a8318e85af27b.html
- https://qinguan.github.io/2018/08/13/rmi-deserialization-vulnerability/
- https://blog.0kami.cn/blog/2020/java-jmx-rmi-20200310/
- https://cloud.tencent.com/developer/article/2472080
- https://rivers.chaitin.cn/blog/cq94eap0lnechd243590
- https://www.cnblogs.com/hetianlab/p/18310050
- https://su18.org/post/rmi-attack/
- https://blog.csdn.net/xxsiyao/article/details/118732687
- https://stackoverflow.com/questions/60537915/how-to-fix-java-jmx-rmi-accessible-without-credentials
- https://www.acunetix.com/vulnerabilities/web/java-management-extensions-jmx-rmi-service-detected/
- https://mogwailabs.de/en/blog/2019/04/attacking-rmi-based-jmx-services/
