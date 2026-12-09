---
title: U-Mail 'edit.php' 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: U-Mail
published: '2008-11-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mm7JRw7aa_P4OiIaYKKK-ptALdmMwzsQ1FiqFJAlQqv7peDx3Qp3BIQ5_E90Rw8-T5NrdNoMvQVPbJg5mODzsGejh1l0
references:
- https://www.exploit-db.com/exploits/6898
- https://qkl.seebug.org/vuldb/ssvid-95448
- https://www.bingdun.com/news/bingdun/7515.htm
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-059954
- https://www.zixuephp.com/html/hkgf/2015_04/28260.html
- https://qkl.seebug.org/vuldb/ssvid-95450
- https://www.zixuephp.com/html/hkgf/2015_04/28244.html
---

# U-Mail 'edit.php' 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mm7JRw7aa_P4OiIaYKKK-ptALdmMwzsQ1FiqFJAlQqv7peDx3Qp3BIQ5_E90Rw8-T5NrdNoMvQVPbJg5mODzsGejh1l0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：U-Mail
- **收录日期**：2008-11-05
- **PoC 状态**：Not yet public

## 描述

U-Mail专家级邮件系统是福洽科技最新推出的第四代企业邮局系统。 U-Mail邮件系统的edit.php文件没有正确地处理HTTP POST参数，远程攻击者可以通过提交恶意请求向webroot下的任意文件写入数据。如果向带有.php扩展的文件写入了PHP代码的话，就可能导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/6898
- https://qkl.seebug.org/vuldb/ssvid-95448
- https://www.bingdun.com/news/bingdun/7515.htm
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2014-059954
- https://www.zixuephp.com/html/hkgf/2015_04/28260.html
- https://qkl.seebug.org/vuldb/ssvid-95450
- https://www.zixuephp.com/html/hkgf/2015_04/28244.html
