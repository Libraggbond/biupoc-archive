---
title: Apache Commons Text StringLookup 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache Commons Text
published: '2022-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/72vZjKeu_FMuGh4-Ybogf3QDGBhf8D5kQT-KR2ZplXN8ZwBbHRapCBNQTT4IrC2gMwh2_uAo6AkbGNhuPpWA0gJvt8mn18nyGIETFCnGTC8L9eEk
references:
- https://nvd.nist.gov/vuln/detail/CVE-2022-42889
- https://security.apache.org/blog/cve-2022-42889/
- https://commons.apache.org/proper/commons-text/
- https://www.exploit-db.com/exploits/52261
- https://www.securonix.com/blog/apache-commons-text4shell/
- https://www.picussecurity.com/resource/blog/apache-commons-text-cve-2022-42889-vulnerability-exploitation-explained
- https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA14u000000kF2KCAU&lang=zh_CN
- https://comate.baidu.com/zh/page/fk8f3s8i7e0
- https://cn-sec.com/archives/1441753.html
- https://blog.csdn.net/learnworm/article/details/127485316
- https://github.com/kljunowsky/CVE-2022-42889-text4shell
- https://www.sentinelone.com/vulnerability-database/cve-2022-42889/
---

# Apache Commons Text StringLookup 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/72vZjKeu_FMuGh4-Ybogf3QDGBhf8D5kQT-KR2ZplXN8ZwBbHRapCBNQTT4IrC2gMwh2_uAo6AkbGNhuPpWA0gJvt8mn18nyGIETFCnGTC8L9eEk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache Commons Text
- **收录日期**：2022-10-14
- **PoC 状态**：Not yet public

## 描述

Apache Commons Text执行变量插值，允许动态评估和扩展属性。插值的标准格式是“${prefix:name}”，其中“prefix”用于定位org.apache.commons.text.lookup的实例。执行插值的StringLookup。从1.5版开始，一直到1.9版，默认的Lookup实例集包括可能导致任意代码执行或与远程服务器联系的插值器。这些查找包括：-“script”-使用JVM脚本执行引擎（javax.script）执行表达式-“dns”-解析dns记录-“url”-从url加载值，如果使用不受信任的配置值，则在受影响版本中使用插值默认值的应用程序可能容易受到远程代码执行或无意中与远程服务器联系的攻击。建议用户升级到Apache Commons Text 1.10.0，默认情况下禁用有问题的插值程序。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2022-42889
- https://security.apache.org/blog/cve-2022-42889/
- https://commons.apache.org/proper/commons-text/
- https://www.exploit-db.com/exploits/52261
- https://www.securonix.com/blog/apache-commons-text4shell/
- https://www.picussecurity.com/resource/blog/apache-commons-text-cve-2022-42889-vulnerability-exploitation-explained
- https://knowledgebase.paloaltonetworks.com/KCSArticleDetail?id=kA14u000000kF2KCAU&lang=zh_CN
- https://comate.baidu.com/zh/page/fk8f3s8i7e0
- https://cn-sec.com/archives/1441753.html
- https://blog.csdn.net/learnworm/article/details/127485316
- https://github.com/kljunowsky/CVE-2022-42889-text4shell
- https://www.sentinelone.com/vulnerability-database/cve-2022-42889/
