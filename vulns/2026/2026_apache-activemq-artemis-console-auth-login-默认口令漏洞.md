---
title: Apache ActiveMQ Artemis /console/auth/login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: apache
product: Apache ActiveMQ Artemis
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LtZM5EXIpl7H8xSUoqMAuvg53AhuYCHYyjz_xDo_fQoECtQp2rouikyul17oVJnQ5l0uFOgpR7WIROpGWDaQQwVDPBGkHKlS4TgMBAKyqNFZVRaa64hlUEU
references:
- https://avd.aliyun.com/detail?id=AVD-02021-0015
- https://www.ddpoc.com/DVB-2025-10016.html
- https://www.cnblogs.com/taoqinggang/articles/18026865
- https://zhuanlan.zhihu.com/p/687530952
- https://disk.scan.cm/zlsec/zlsec_info/document/wiki/_book/PeiQi_Wiki/Web%E6%9C%8D%E5%8A%A1%E5%99%A8%E6%BC%8F%E6%B4%9E/Apache/Apache%20ActiveMQ/Apache%20ActiveMQ%20Console%E6%8E%A7%E5%88%B6%E5%8F%B0%E9%BB%98%E8%AE%A4%E5%BC%B1%E5%8F%A3%E4%BB%A4.md
- https://zone.ci/aliyun/ali_highrisk/11692.html
- https://github.com/projectdiscovery/nuclei-templates/issues/15762
- https://www.acunetix.com/vulnerabilities/web/apache-activemq-default-administrative-credentials/
- https://pentest-tools.com/vulnerabilities-exploits/apache-activemq-artemis-console-default-login_27314
- https://artemis.apache.org/components/artemis/documentation/latest/security.html
---

# Apache ActiveMQ Artemis /console/auth/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LtZM5EXIpl7H8xSUoqMAuvg53AhuYCHYyjz_xDo_fQoECtQp2rouikyul17oVJnQ5l0uFOgpR7WIROpGWDaQQwVDPBGkHKlS4TgMBAKyqNFZVRaa64hlUEU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Apache ActiveMQ Artemis
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

Apache ActiveMQ Artemis 是 Apache ActiveMQ 的下一代消息代理，采用异步架构设计，提供高性能的消息传递、支持多协议（AMQP、MQTT、STOMP、OpenWire、HornetQ）、内置管理控制台、JMS 兼容性等核心功能，广泛应用于企业级消息中间件、微服务通信、大数据处理等场景。Apache ActiveMQ Artemis Console 是 Artemis 的 Web 管理控制台，提供可视化的消息队列管理、连接管理、用户管理等功能。Artemis Console 存在默认口令漏洞，系统预设管理员账户 artemis/artemis 可能未被修改，攻击者可直接利用这些凭据登录控制台获取完整的管理权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-02021-0015
- https://www.ddpoc.com/DVB-2025-10016.html
- https://www.cnblogs.com/taoqinggang/articles/18026865
- https://zhuanlan.zhihu.com/p/687530952
- https://disk.scan.cm/zlsec/zlsec_info/document/wiki/_book/PeiQi_Wiki/Web%E6%9C%8D%E5%8A%A1%E5%99%A8%E6%BC%8F%E6%B4%9E/Apache/Apache%20ActiveMQ/Apache%20ActiveMQ%20Console%E6%8E%A7%E5%88%B6%E5%8F%B0%E9%BB%98%E8%AE%A4%E5%BC%B1%E5%8F%A3%E4%BB%A4.md
- https://zone.ci/aliyun/ali_highrisk/11692.html
- https://github.com/projectdiscovery/nuclei-templates/issues/15762
- https://www.acunetix.com/vulnerabilities/web/apache-activemq-default-administrative-credentials/
- https://pentest-tools.com/vulnerabilities-exploits/apache-activemq-artemis-console-default-login_27314
- https://artemis.apache.org/components/artemis/documentation/latest/security.html
