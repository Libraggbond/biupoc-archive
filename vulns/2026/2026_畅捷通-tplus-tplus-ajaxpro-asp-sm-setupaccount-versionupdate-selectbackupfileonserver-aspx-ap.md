---
title: 畅捷通-TPlus /tplus/ajaxpro/ASP_sm_setupaccount_versionupdate_selectbackupfileonserver_aspx App_Web_selectbackupfileonserver.aspx.1cbd2a00.ashx 目录遍历漏洞
cve: ''
severity: 高危
type: 目录遍历
vendor: 用友
product: 畅捷通TPlus
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/V7SKBXS8oCjFo5XBakuf2gf_9irg4UJPnderw62jybhM9gHhu_uykvkTN_ozII94lWTfY7iYcMQU5bBq7nrtGxIb7ZOFFxo7dpDXOlOVl5Xco4zD4OthQmzqbVCaf_cXp5SNkRhxqPxee4RbhDlt9KBWX03ZGtC09qKYMYQ-TeEftXakogsNooHFyfbIWIwW6NfSziRpKjie32lI3azZzF0Y
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%94%A8%E5%8F%8B-%E7%95%85%E6%8D%B7%E9%80%9AT+-Upload.aspx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2578791.html
- https://blog.csdn.net/qq_34780861/article/details/137463828
- https://www.cnblogs.com/pursue-security/p/17684714.html
- http://www.sxxdckj.com/cms/a/chang-jie-tong-xin-xi-ji-shu-gu-fen-you-xian-gong-si-chang-jie-tong-T-cun-zai-mu-lu-bian-li-lou-dong.html
---

# 畅捷通-TPlus /tplus/ajaxpro/ASP_sm_setupaccount_versionupdate_selectbackupfileonserver_aspx App_Web_selectbackupfileonserver.aspx.1cbd2a00.ashx 目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/V7SKBXS8oCjFo5XBakuf2gf_9irg4UJPnderw62jybhM9gHhu_uykvkTN_ozII94lWTfY7iYcMQU5bBq7nrtGxIb7ZOFFxo7dpDXOlOVl5Xco4zD4OthQmzqbVCaf_cXp5SNkRhxqPxee4RbhDlt9KBWX03ZGtC09qKYMYQ-TeEftXakogsNooHFyfbIWIwW6NfSziRpKjie32lI3azZzF0Y) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历
- **影响产品**：畅捷通TPlus
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

畅捷通T+是畅捷通公司推出的一款企业管理软件，其/ajaxpro/ASP.sm_setupaccount_versionupdate_selectbackupfileonserver_aspx,App_Web_selectbackupfileonserver.aspx.1cbd2a00.ashx接口的LoadTreeNode方法存在目录遍历漏洞。由于应用未对用户传入的backpath参数进行严格的路径校验和过滤，攻击者可通过构造恶意的路径参数，遍历服务器任意目录并读取敏感文件内容，导致服务器敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E7%94%A8%E5%8F%8B-%E7%95%85%E6%8D%B7%E9%80%9AT+-Upload.aspx-%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2578791.html
- https://blog.csdn.net/qq_34780861/article/details/137463828
- https://www.cnblogs.com/pursue-security/p/17684714.html
- http://www.sxxdckj.com/cms/a/chang-jie-tong-xin-xi-ji-shu-gu-fen-you-xian-gong-si-chang-jie-tong-T-cun-zai-mu-lu-bian-li-lou-dong.html
